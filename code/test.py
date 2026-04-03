import pandas

data = pandas.read_excel(r"handled_twice.xlsx", sheet_name=None)
state = list(data)

print(state)
