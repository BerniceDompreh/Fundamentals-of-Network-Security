
import pandas as pd

df = pd.read_csv('test.csv')

domains = set()

for index, row in df.iterrows():
    if row['Protocol'] == 'DNS':
        info = str(row['Info'])
        domain = info.split()[-1]
        if "." in domain:
            domains.add(domain)

domain_df = pd.DataFrame(domains, columns = ['Domains'])

domain_df.to_csv('domain_log', index = False)



