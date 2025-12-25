# Telugu Movie Recommendation System using Model-Based AI Agent

## Overview
This project is a **Telugu Movie Recommendation System** developed using Python and Pandas.  
It works as a **Model-Based AI Agent**, where the agent uses a stored dataset of Telugu movies to recommend similar movies based on shared attributes.

The system provides recommendations by comparing:
- Director
- Actor
- Genre

---

## AI Agent Type
**Model-Based AI Agent**

### Explanation
- The agent maintains an internal model in the form of a Telugu movie dataset.
- It uses this stored knowledge to make intelligent recommendations.
- Decisions are based on similarity analysis rather than real-time learning.

---

## Features
- Works **only with Telugu movies**
- Accepts a Telugu movie name as input
- Validates movie availability in the dataset
- Displays details of the selected movie
- Recommends similar Telugu movies
- Categorizes recommendations as:
  - Best Match
  - Relevant Match

---

## Technologies Used
- Python
- Pandas
- CSV Dataset

---

## Dataset Description
The dataset file (`dataset.csv`) contains **only Telugu movies** with the following columns:

| movie | director | actor | genre |
|------|----------|-------|-------|

---
## sample output

Enter movie name: Eega

Input Movie Details:
Director: Rajamouli
Actor: Nani
Genre: Fantasy

Recommended Movies:
- Baahubali (Relevant Match)
- Baahubali 2 (Relevant Match)
- RRR (Relevant Match)
- Magadheera (Best Match)
- Eega (Best Match)
- Chatrapathi (Relevant Match)
- Vikramarkudu (Relevant Match)
- Maryada Ramanna (Relevant Match)
- Sye (Relevant Match)
- VeeraSimha (Relevant Match)
- VeeraSimhaReturns (Relevant Match)
- DharmaYoddha (Relevant Match)
- KalaChakra (Best Match)
- RakshaVeerudu (Relevant Match)
- YuvaSamrat (Relevant Match)
- DesaRakshak (Relevant Match)
- SimhaRathna (Relevant Match)
- AgniParvam (Best Match)
- RudraShakti (Relevant Match)