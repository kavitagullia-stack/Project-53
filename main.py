import sqlite3
import pandas as p
database="database.sqlite"
connection=sqlite3.connect(database)
print("Open data successfully")
tables=p.read_sql("""select * from sqlite_master where type='table';""",connection)
print(tables)
Match=p.read_sql("""Select * from Match;""",connection)
print(Match)
Match=p.read_sql("""select * from Match where Man_of_the_Match>50;""",connection)
print(Match)
Match=p.read_sql("""select * from Match where Match_Winner=2;""",connection)
print(Match)
Match=p.read_sql("""select name from pragma_table_info('Match')""",connection)
print(Match)
Team=p.read_sql("""Select * from Team;""",connection)
print (Team)
Match=p.read_sql("""select count (*) from Match where Match_Winner=7; """,connection)
print(Match)