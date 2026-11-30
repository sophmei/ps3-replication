"""Reproduce Table 7: regional geographical robustness (PS3).

Run: python table7.py [path/to/Replication_DB_Regional.dta]
Requires pandas and statsmodels. Writes table7.csv and table7.tex.
"""
from pathlib import Path
import argparse
import pandas as pd
import statsmodels.formula.api as smf


def stars(p):
    return '***' if p < .01 else '**' if p < .05 else '*' if p < .10 else ''


def build_table(data):
    data = data.dropna(subset=['leave_share', 'import_shock', 'nuts1', 'nuts2']).copy()
    specs = [('nuts1', 'nuts2'), ('nuts1', 'nuts1'),
             ('nuts2', 'nuts2'), ('nuts2', 'nuts1')]
    table = pd.DataFrame()
    for i, (fe, cluster) in enumerate(specs, 1):
        m = smf.ols(f'leave_share ~ import_shock + C({fe})', data=data).fit(
            cov_type='cluster', cov_kwds={'groups': data[cluster]}, use_t=True)
        b, se, p = (x['import_shock'] for x in (m.params, m.bse, m.pvalues))
        table[f'({i})'] = pd.Series({
            'Import Shock': f'{b:.3f}{stars(p)}',
            '': f'[{se:.3f}]',
            'p-value': f'{p:.3f}',
            'NUTS-1 Fixed Effects': 'Y' if fe == 'nuts1' else 'N',
            'NUTS-2 Fixed Effects': 'Y' if fe == 'nuts2' else 'N',
            'Clustering': 'NUTS-1' if cluster == 'nuts1' else 'NUTS-2',
            'Number of Clusters': data[cluster].nunique(),
            'Observations': int(m.nobs),
            'R-Squared': f'{m.rsquared:.3f}',
            'Adjusted R-Squared': f'{m.rsquared_adj:.3f}',
            'Model': 'Linear',
        })
    table.index.name = 'VARIABLES'
    return table


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', nargs='?', type=Path, default=Path('Replication_DB_Regional.dta'))
    parser.add_argument('--output-dir', type=Path, default=Path('.'))
    args = parser.parse_args()
    table = build_table(pd.read_stata(args.data))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    table.to_csv(args.output_dir / 'table7.csv')
    table.to_latex(args.output_dir / 'table7.tex', escape=True,
                   caption='Robustness to Alternative Geographical Specifications',
                   label='tab:regional_robustness', column_format='lcccc')
    print(table.to_string())
    print('\nColumn 1 replicates Table 1, column 1, in Colantone and Stanig (2018).')
    print('Cluster-robust standard errors in brackets; t(G-1) p-values.')
    print('*** p < 0.01, ** p < 0.05, * p < 0.10.')


if __name__ == '__main__':
    main()
