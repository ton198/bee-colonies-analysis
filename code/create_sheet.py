import pandas

name = "handled_twice.xlsx"

frame = pandas.DataFrame()

with pandas.ExcelWriter(name, mode="w") as writer:
    frame.to_excel(writer)
