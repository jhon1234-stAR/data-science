import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

import plotly
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

data = pd.read_csv("C:/Users/leono/OneDrive/desktop/data science/matblock/covid_data.csv")
print(data.head())

data = data[['Province_State', 'Country_Region', 'Last_Update', 'Lat', 'Long_', 'Confirmed', 'Recovered', 'Deaths', 'Active']]

data.columns = ('State', 'Country', 'Last_Update', 'Lat', 'Long', 'Confirmed', 'Recovered', 'Deaths', 'Active')

data['State'].fillna(value = ' ', inplace = True)


"""top10_confirmed = pd.DataFrame(data.groupby('Country')['Confirmed'].sum().nlargest(10).sort_values(ascending = False))
fig1 = px.scatter(top10_confirmed, x = top10_confirmed.index, y = 'Confirmed', size = 'Confirmed', size_max = 120,
                  color = top10_confirmed.index, title = "Top 10 Countries by Confirmed Cases" )
fig1.write_html('Fig1.html', auto_open=True)
"""



"""top10_deaths = pd.DataFrame(data.groupby('Country')['Deaths'].sum().nlargest(10).sort_values(ascending = False))
fig2 = px.scatter(top10_deaths, x = top10_deaths.index, y = 'Deaths', size = 'Deaths', size_max = 120,
                  color = top10_deaths.index, title = "Top 10 Countries by Deaths" )
fig2.write_html('Fig2.html', auto_open=True)

"""
"""top10_recovered = pd.DataFrame(data.groupby('Country')['Recovered'].sum().nlargest(10).sort_values(ascending = False))
fig3 = px.bar(top10_recovered, x = top10_recovered.index, y = 'Recovered', height = 600, color = 'Recovered', title = 'Top 10 Recovered Cases')
fig3.write_html('Fig3.html', auto_open=True)"""

"""topStates_US = data["Country"]=="US"
print(topStates_US)
topStates_US=data[topStates_US].nlargest(5,"Confirmed")



topStates_Japan = data["Country"]=="Japan"
print(topStates_Japan)
topStates_Japan=data[topStates_Japan].nlargest(5,"Confirmed")

fig4 = go.Figure(data=[
    go.Bar(name="Confirmed Cases", x=topStates_US["Confirmed"], y=topStates_US["State"], orientation="h"),
    go.Bar(name="Confirmed Cases", x=topStates_Japan["Confirmed"], y=topStates_Japan["State"], orientation="h")
])
fig4.write_html('Fig4.html', auto_open=True)"""



topStates_US = data[data["Country"] == "US"].nlargest(5, "Confirmed")

fig5 = go.Figure(data=[
    go.Bar(name="Confirmed Cases", x=topStates_US["State"], y=topStates_US["Confirmed"]),
    go.Bar(name="Recovered Cases", x=topStates_US["State"], y=topStates_US["Recovered"]),
    go.Bar(name="Deaths", x=topStates_US["State"], y=topStates_US["Deaths"])
])

fig5.update_layout(
    barmode='group',
    title='Top 5 US States: Confirmed, Recovered, and Deaths',
    xaxis_title='State',
    yaxis_title='Count'
)

fig5.write_html('Fig5.html', auto_open=True)