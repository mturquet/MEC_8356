# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 09:56:58 2025

@author: Eliott
"""

import pandas as pd
from io import BytesIO
import requests

url = "https://polymtlca-my.sharepoint.com/personal/.../_layouts/15/download.aspx?share=Eexample12345"
r = requests.get(url)
r.raise_for_status()
df = pd.read_excel(BytesIO(r.content), engine="openpyxl")
print(df.head())

