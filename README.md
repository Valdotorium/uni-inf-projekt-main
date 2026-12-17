**Goal**: analyze historic DB delay data and provide insights into common patterns.
(where do delays accumulate, which transfers can be made or not)

The user should be able to look up specific stations, routes and maybe even connections. 

For the results there is a beautiful moder frondend using niceGUI.

Data source: deutsche-bahn-data
Libraries: pandas, requests, niceGUI, ...?

Design:
The GUI and the Analysis part should completely work on their own (like two separate "modules", for better documentation, simplicity and debugging)