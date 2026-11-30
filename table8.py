"""Reproduce Table 8: individual-level geographical robustness (PS3).

Run: python table8.py [path/to/Replication_DB_Individual_Wave8.dta]
Requires pandas and statsmodels. Writes table8.csv and table8.tex.
The weighted GLM and clustered covariance follow the original notebook.
Statsmodels may warn that clustered covariance is not fully supported with
frequency weights; this implementation is retained to reproduce the report.
"""
from pathlib import Path
import argparse
import pandas as pd
import statsmodels.api as sm


def stars(p):
    return '***' if p < .01 else '**' if p < .05 else '*' if p < .10 else ''


def build_table(data):
    data = data.dropna(subset=[
        'leave', 'import_shock', 'immigrant_share', 'immigrant_arrivals',
        'age', 'gender', 'education', 'nuts1code', 'nuts2', 'wt_full_W8'])
    data = data.loc[data.wt_full_W8 > 0].copy()
    specs = [('nuts1code', 'nuts2'), ('nuts1code', 'nuts1code'),
             ('nuts2', 'nuts2'), ('nuts2', 'nuts1code')]
    table = pd.DataFrame()
    for i, (fe, cluster) in enumerate(specs, 1):
        formula = ('leave ~ import_shock + immigrant_share + immigrant_arrivals '
                   f'+ age + gender + C(education) + C({fe})')
        m = sm.GLM.from_formula(
            formula, data=data,
            family=sm.families.Binomial(link=sm.families.links.Probit()),
            freq_weights=data.wt_full_W8).fit(
                cov_type='cluster', cov_kwds={'groups': data[cluster]}, use_t=True)
        b, se, p = (x['import_shock'] for x in (m.params, m.bse, m.pvalues))
        table[f'({i})'] = pd.Series({
            'Import Shock': f'{b:.3f}{stars(p)}',
            '': f'[{se:.3f}]',
            'p-value': f'{p:.3f}',
            'NUTS-1 Fixed Effects': 'Y' if fe == 'nuts1code' else 'N',
            'NUTS-2 Fixed Effects': 'Y' if fe == 'nuts2' else 'N',
            'Clustering': 'NUTS-1' if cluster == 'nuts1code' else 'NUTS-2',
            'Number of Clusters': data[cluster].nunique(),
            'Observations': int(m.nobs),
            'Survey Weights': 'Y',
            'Model': 'Probit',
        })
    table.index.name = 'VARIABLES'
    return table


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', nargs='?', type=Path, default=Path('Replication_DB_Individual_Wave8.dta'))
    parser.add_argument('--output-dir', type=Path, default=Path('.'))
    args = parser.parse_args()
    table = build_table(pd.read_stata(args.data, convert_categoricals=False))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    table.to_csv(args.output_dir / 'table8.csv')
    table.to_latex(args.output_dir / 'table8.tex', escape=True,
                   caption='Individual-Level Robustness to Alternative Geographical Specifications',
                   label='tab:individual_robustness', column_format='lcccc')
    print(table.to_string())
    print('\nFull-control specification of Table 3, column 4, in Colantone and Stanig (2018);')
    print('fixed effects and clustering differ. Survey-weighted probit.')
    print('Cluster-robust standard errors in brackets; t(G-1) p-values.')
    print('*** p < 0.01, ** p < 0.05, * p < 0.10.')


if __name__ == '__main__':
    main()
