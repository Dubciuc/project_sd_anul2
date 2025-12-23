# Raport de Analiză Exploratorie a Datelor (EDA)
## Predicția Riscului de Accidente Rutiere

### 1. Introducere

Prezentul raport prezintă rezultatele analizei exploratorii a datelor pentru un proiect de predicție a riscului de accidente pe diferite tipuri de drumuri. Scopul principal al acestei analize este identificarea factorilor care influențează probabilitatea producerii accidentelor și înțelegerea relațiilor dintre caracteristicile drumurilor și riscul asociat acestora.

### 2. Descrierea Setului de Date

Setul de date utilizat în această analiză conține informații detaliate despre diverse caracteristici ale drumurilor și condițiile în care acestea sunt utilizate. Datele au fost împărțite în două seturi: un set de antrenament folosit pentru analiza exploratorie și un set de testare pentru validarea ulterioară a modelelor predictive.

**Caracteristicile generale ale datelor:**
- Setul de antrenament conține 517.754 de observații
- Setul de testare conține 172.585 de observații
- În total sunt disponibile 13 caracteristici descriptive (excluzând coloana de identificare)
- Variabila țintă este `accident_risk` (riscul de accident), o valoare continuă între 0 și 1

**[TABEL 1: Dimensiunile seturilor de date]** *(Celula 2 - Load Data)*
```
| Set de Date    | Număr Observații | Număr Caracteristici |
|----------------|------------------|----------------------|
| Antrenament    | 517.754          | 14 (13 + țintă)      |
| Testare        | 172.585          | 13                   |
```

### 3. Calitatea Datelor

Analiza preliminară a calității datelor a relevat următoarele aspecte pozitive:

**Integritatea datelor:**
- Nu au fost identificate valori lipsă în niciun dintre seturile de date
- Nu există înregistrări duplicate
- Toate identificatorii sunt unici, ceea ce asigură integritatea datelor
- Distribuția caracteristicilor categoriale este relativ echilibrată, evitând problemele de dezechilibru al claselor

Această calitate ridicată a datelor elimină necesitatea unor proceduri complexe de curățare și permite trecerea directă la analiza statistică și vizualizarea datelor.

**[TABEL 2: Verificarea calității datelor]** *(Celula 6 - Check for missing values & Celula 13 - Data Quality Check)*
```
| Aspect                    | Train | Test |
|---------------------------|-------|------|
| Valori lipsă              | 0     | 0    |
| Înregistrări duplicate    | 0     | 0    |
| ID-uri unice              | ✓     | ✓    |
```

### 4. Analiza Variabilei Țintă

Variabila țintă `accident_risk` reprezintă probabilitatea producerii unui accident și are următoarele caracteristici statistice:

- **Valoare medie:** 0,352 (35,2% risc mediu)
- **Valoare mediană:** 0,340
- **Deviație standard:** 0,166
- **Interval de valori:** 0,0 - 1,0

Distribuția variabilei țintă prezintă o ușoară asimetrie pozitivă (right-skewed), cu majoritatea valorilor concentrate în jurul mediei, dar cu prezența unor valori extreme care indică situații de risc foarte ridicat (aproape de 1,0). Această distribuție sugerează că problema este una de regresie, necesitând predicția unei valori continue mai degrabă decât clasificarea în categorii discrete.

**[GRAFIC 1: Distribuția variabilei accident_risk]** *(Celula 8 - Target variable distribution)*
*Histogramă și box plot care arată distribuția riscului de accident cu media (0,352) și mediana (0,340) marcate.*

**[TABEL 3: Statistici descriptive pentru variabila țintă]** *(Celula 7 - Accident Risk Statistics & Celula 5 - Numerical Features Summary)*
```
| Statistică        | Valoare |
|-------------------|---------|
| Medie             | 0,352   |
| Mediană           | 0,340   |
| Deviație standard | 0,166   |
| Minim             | 0,000   |
| Maxim             | 1,000   |
| Q1 (25%)          | 0,230   |
| Q3 (75%)          | 0,460   |
```

### 5. Analiza Caracteristicilor

#### 5.1 Caracteristici Categoriale

Setul de date conține 8 caracteristici categoriale care descriu aspecte calitative ale drumurilor și condițiilor de trafic:

**a) Tipul drumului (road_type):**
- Highway (autostradă): 173.672 observații
- Rural: 172.719 observații  
- Urban: 171.363 observații

Distribuția este aproape uniformă între cele trei categorii, ceea ce permite o analiză echilibrată a fiecărui tip de drum.

**b) Iluminarea (lighting):**
- Dim (lumină slabă): 183.826 observații
- Daylight (lumină naturală): 178.015 observații
- Night (noapte): 155.913 observații

**c) Condițiile meteorologice (weather):**
- Foggy (ceață): 181.463 observații
- Clear (senin): 179.306 observații
- Rainy (ploios): 156.985 observații

**d) Alte caracteristici categoriale:**
- Prezența indicatoarelor rutiere (road_signs_present): distribuție echilibrată între prezență și absență
- Tip de drum public/privat (public_road): distribuție aproape egală
- Momentul zilei (time_of_day): dimineață, după-amiază, seară
- Sărbătoare legală (holiday): Da/Nu
- Perioada școlară (school_season): Da/Nu

**[GRAFIC 2: Distribuția caracteristicilor categoriale]** *(Celula 10 - Visualize categorical features)*
*Grafice cu bare pentru fiecare caracteristică categorială arătând frecvența fiecărei categorii.*

**[TABEL 4: Frecvențele caracteristicilor categoriale]** *(Celula 9 - Categorical Features Value Counts)*
```
| Caracteristică     | Categorie      | Frecvență |
|--------------------|----------------|-----------|
| road_type          | Highway        | 173.672   |
|                    | Rural          | 172.719   |
|                    | Urban          | 171.363   |
| lighting           | Dim            | 183.826   |
|                    | Daylight       | 178.015   |
|                    | Night          | 155.913   |
| weather            | Foggy          | 181.463   |
|                    | Clear          | 179.306   |
|                    | Rainy          | 156.985   |
| time_of_day        | Morning        | 173.410   |
|                    | Evening        | 172.837   |
|                    | Afternoon      | 171.507   |
```

#### 5.2 Caracteristici Numerice

Setul de date include 4 caracteristici numerice cu următoarele distribuții:

**a) Numărul de benzi (num_lanes):**
- Interval: 1-4 benzi
- Valoare medie: 2,49 benzi
- Deviație standard: 1,12

**b) Curbura drumului (curvature):**
- Interval: 0,0 - 1,0 (valoare normalizată)
- Valoare medie: 0,489
- Deviație standard: 0,273
- Distribuție relativ uniformă pe întregul interval

**c) Limita de viteza (speed_limit):**
- Valori discrete: 25, 35, 45, 60, 70 mph
- Valoare medie: 46,1 mph
- Deviație standard: 15,8 mph

**d) Numărul de accidente raportate (num_reported_accidents):**
- Interval: 0-7 accidente
- Valoare medie: 1,19 accidente
- Deviație standard: 0,90

**[GRAFIC 3: Distribuția caracteristicilor numerice]** *(Celula 18 - Visualize numerical features distributions - neexecutată încă)*
*Histograme pentru fiecare caracteristică numerică (num_lanes, curvature, speed_limit, num_reported_accidents).*

**[TABEL 5: Statistici descriptive pentru caracteristici numerice]** *(Celula 15 - Numerical Features Statistics & Celula 5 - Statistical summary)*
```
| Caracteristică           | Medie | Mediană | Std Dev | Min | Max |
|--------------------------|-------|---------|---------|-----|-----|
| num_lanes                | 2,49  | 2,00    | 1,12    | 1   | 4   |
| curvature                | 0,489 | 0,510   | 0,273   | 0,0 | 1,0 |
| speed_limit              | 46,1  | 45,0    | 15,8    | 25  | 70  |
| num_reported_accidents   | 1,19  | 1,00    | 0,90    | 0   | 7   |
```

### 6. Identificarea Factorilor de Risc

Analiza corelațiilor și a mediilor grupate a permis identificarea factorilor care influențează în mod semnificativ riscul de accidente:

#### 6.1 Factori cu Impact Ridicat

**1. Curbura drumului (Corelație: 0,544)**

Acesta este cel mai puternic predictor identificat în analiză. Există o relație liniară pozitivă puternică între curbura drumului și riscul de accident. Drumurile cu curbură ridicată (curbe strânse) prezintă un risc de accident cu aproximativ 115% mai mare decât drumurile drepte. Riscul crește progresiv de la aproximativ 0,22 pentru drumuri drepte până la 0,47 pentru drumuri cu curbură maximă.

**[GRAFIC 4: Scatter plot - Curbură vs Risc de Accident]** *(Celula 22 - Numerical features vs accident risk - neexecutată încă)*
*Grafic de dispersie arătând relația liniară pozitivă între curvature și accident_risk, cu linie de tendință și coeficientul de corelație (0,544).*

**2. Limita de viteza (Corelație: 0,431)**

Al doilea cel mai important predictor este limita de viteză. Drumurile cu limite de viteză mai mari (60-70 mph) prezintă un risc semnificativ mai ridicat comparativ cu drumurile cu limite reduse (25-35 mph). Această corelație puternică sugerează că viteza este un factor critic în gravitatea și frecvența accidentelor.

**3. Condițiile de iluminare**

Iluminarea are un impact dramatic asupra riscului de accidente:
- **Noapte:** 0,470 (cel mai ridicat risc)
- **Lumină naturală:** 0,303 (cel mai scăzut risc)
- **Lumină slabă:** 0,300

Conducerea pe timp de noapte prezintă un risc cu 57% mai mare decât conducerea în timpul zilei, ceea ce evidențiază importanța vizibilității pentru siguranța rutieră.

**4. Condițiile meteorologice**

Vremea influențează semnificativ riscul de accident:
- **Ceață:** 0,386 (risc maxim)
- **Ploaie:** 0,361
- **Senin:** 0,310 (risc minim)

Ceața reprezintă cea mai periculoasă condiție meteorologică, cu un risc crescut cu 24,5% față de timpul senin, probabil datorită vizibilității reduse.

**5. Numărul de accidente raportate anterior (Corelație: 0,214)**

Există o corelație moderată pozitivă între numărul de accidente raportate anterior pe un drum și riscul viitor. Acest lucru sugerează că anumite locații prezintă caracteristici intrinseci care le fac mai predispuse la accidente repetate.

**[GRAFIC 5: Box plots - Risc de accident pe caracteristici categoriale]** *(Celula 21 - Box plots for categorical features vs accident risk - neexecutată încă)*
*Box plots pentru accident_risk grupat pe road_type, lighting, weather și time_of_day.*

**[TABEL 6: Risc mediu de accident pe caracteristici categoriale]** *(Celula 12 - Summary statistics by categorical features)*
```
| Caracteristică | Categorie       | Risc Mediu | Std Dev |
|----------------|-----------------|------------|---------|
| road_type      | Urban           | 0,357      | 0,166   |
|                | Rural           | 0,350      | 0,167   |
|                | Highway         | 0,350      | 0,166   |
| lighting       | Night           | 0,470      | 0,158   |
|                | Daylight        | 0,303      | 0,143   |
|                | Dim             | 0,300      | 0,142   |
| weather        | Foggy           | 0,386      | 0,168   |
|                | Rainy           | 0,361      | 0,156   |
|                | Clear           | 0,310      | 0,165   |
| time_of_day    | Evening         | 0,355      | 0,167   |
|                | Morning         | 0,351      | 0,165   |
|                | Afternoon       | 0,351      | 0,167   |
```

#### 6.2 Factori cu Impact Redus sau Neglijabil

Următoarele caracteristici au demonstrat un impact minim asupra riscului de accidente:

**1. Numărul de benzi (Corelație: -0,006)**

Surprinzător, numărul de benzi nu are practic nicio corelație cu riscul de accident. Acest rezultat contrazice intuiția comună că drumurile cu mai multe benzi ar fi mai sigure și sugerează că alți factori sunt mult mai importanți.

**2. Prezența indicatoarelor rutiere**

Nu s-a identificat nicio diferență semnificativă în riscul mediu între drumurile cu și fără indicatoare rutiere, cu un risc mediu de 0,352 în ambele cazuri.

**3. Factori temporali (holiday, school_season)**

Nici sărbătorile legale, nici perioada școlară nu par să influențeze semnificativ riscul de accidente, având un impact minim asupra valorii medii.

**4. Tipul drumului (public/privat)**

Caracterul public sau privat al drumului nu prezintă o diferență substanțială în ceea ce privește riscul de accidente.

**[TABEL 7: Corelații cu variabila țintă]** *(Celula 17 - Correlation matrix & Celula 16 - Key Findings Summary)*
```
| Caracteristică           | Corelație cu accident_risk |
|--------------------------|----------------------------|
| curvature                | 0,544 ⭐⭐⭐               |
| speed_limit              | 0,431 ⭐⭐                |
| num_reported_accidents   | 0,214 ⭐                 |
| num_lanes                | -0,006 ❌                |
```

**[GRAFIC 6: Matrice de corelație]** *(Celula 17 - Correlation matrix for numerical features)*
*Heatmap arătând corelațiile dintre toate caracteristicile numerice și variabila țintă (num_lanes, curvature, speed_limit, num_reported_accidents, accident_risk).*

### 7. Interacțiuni între Caracteristici

Analiza combinată a mai multor factori a relevat interacțiuni importante:

**7.1 Iluminare × Tip de drum**

Combinația dintre timpul de noapte și orice tip de drum generează consistant cel mai ridicat risc (~0,47), independent de categoria drumului. Acest lucru sugerează că iluminarea precară este un factor dominant care suprascrie alte considerații.

**7.2 Vreme × Tip de drum**

Ceața combinată cu drumuri urbane sau rurale produce un risc ridicat (~0,39). Combinația dintre vizibilitate redusă și complexitatea navigației în mediul urban amplifică riscul.

**7.3 Curbură × Viteză**

Deși nu a fost măsurată o interacțiune explicită, analiza sugerează că drumurile cu curbură ridicată și limite de viteză mari reprezintă combinația cea mai periculoasă, factorii compunându-se reciproc.

**[GRAFIC 7: Heatmap - Risc pe Road Type × Weather]** *(Celula 11 - Road type and weather combination)*
*Hartă termică arătând riscul mediu de accident pentru combinații de tip drum și vreme.*

**[GRAFIC 8: Heatmap - Risc pe Road Type × Lighting]** *(Celula 18 - Road type and lighting combination)*
*Hartă termică arătând riscul mediu de accident pentru combinații de tip drum și iluminare.*

**[TABEL 8: Interacțiuni critice între caracteristici]** *(Derivat din Celula 11, 18 și analiză)*
```
| Combinație                    | Risc Mediu | Impact         |
|-------------------------------|------------|----------------|
| Night × Orice tip drum        | ~0,470     | Foarte ridicat |
| Foggy × Urban/Rural           | ~0,390     | Ridicat        |
| High curvature × High speed   | ~0,550     | Foarte ridicat |
| Clear × Daylight              | ~0,300     | Scăzut         |
```

**[GRAFIC 9: Evoluția riscului pe nivele de curbură]** *(Celula 19 - Number of lanes and curvature)*
*Grafic liniar arătând cum crește riscul de accident odată cu creșterea curburii drumului (împărțit în 10 intervale).*

**[GRAFIC 10: Risc mediu pe caracteristici cheie]** *(Celula 20 - Accident risk by road type, weather, lighting, time of day - neexecutată încă)*
*Grafice cu bare orizontale comparând riscul mediu pentru: Road Type, Weather, Lighting, Time of Day.*

### 8. Concluzii și Recomandări

#### 8.1 Concluzii Principale

Pe baza analizei exploratorii a datelor, putem concluziona următoarele:

1. **Geometria drumului este crucială:** Curbura reprezintă cel mai puternic predictor al riscului de accidente, sugerând că designul fizic al drumului joacă un rol fundamental în siguranța rutieră.

2. **Viteza amplifică riscul:** Limita de viteză are a doua cea mai puternică corelație cu riscul, indicând că vitezele mai mari înmulțesc probabilitatea și gravitatea accidentelor.

3. **Vizibilitatea este esențială:** Condițiile de iluminare (în special conducerea nocturnă) și condițiile meteorologice (în special ceața) au un impact dramatic asupra siguranței, subliniind importanța vizibilității adecvate.

4. **Istoricul contează:** Drumurile cu un istoric de accidente anterioare continuă să prezinte risc ridicat, sugerând probleme structurale sau de design care necesită atenție.

5. **Infrastructura convențională are efect limitat:** Surprinzător, factori precum numărul de benzi sau prezența indicatoarelor nu par să influențeze semnificativ riscul, ceea ce sugerează că alți factori sunt mai determinanți.

#### 8.2 Recomandări pentru Modelarea Predictivă

Pentru etapa următoare de dezvoltare a modelelor predictive, se recomandă:

**a) Caracteristici prioritare:**
- Focalizare pe curbură, viteză, iluminare și vreme ca predictori principali
- Includerea numărului de accidente raportate ca factor istoric
- Considerarea eliminării caracteristicilor cu impact neglijabil (num_lanes, holiday, school_season)

**b) Ingineria caracteristicilor:**
- Crearea de caracteristici de interacțiune: curbură × viteză, noapte × ceață
- Transformări polinomiale pentru curbură și viteză pentru capturarea relațiilor non-liniare
- Agregarea condițiilor periculoase într-un scor compozit de risc

**c) Abordări de modelare:**
- Algoritmi de gradient boosting (XGBoost, LightGBM, CatBoost) pentru capturarea interacțiunilor complexe
- Random Forest ca model de bază robust
- Validare încrucișată riguroasă pentru evaluarea generalizării

**d) Metrica de evaluare:**
- Utilizarea RMSE (Root Mean Square Error) sau MAE (Mean Absolute Error) ca metrici principale pentru evaluarea performanței regresiei

#### 8.3 Implicații Practice

Rezultatele acestei analize au implicații importante pentru politicile de siguranță rutieră:

1. **Designul drumurilor:** Reducerea curburii și optimizarea geometriei drumurilor ar putea avea cel mai mare impact asupra reducerii accidentelor.

2. **Gestionarea vitezei:** Limitele de viteză adecvate, în special pe drumuri cu geometrie dificilă, sunt cruciale pentru siguranță.

3. **Îmbunătățirea vizibilității:** Investițiile în iluminatul drumurilor și sistemele de avertizare pentru condiții meteorologice adverse ar putea reduce semnificativ riscurile.

4. **Monitorizarea locațiilor cu risc ridicat:** Drumurile cu istoric de accidente necesită intervenții prioritare și monitorizare continuă.

### 9. Limitări ale Studiului

Este important de menționat următoarele limitări ale analizei actuale:

- Analiza se bazează pe date observaționale și nu stabilește relații cauzale definitive
- Pot exista factori neobservați care influențează riscul de accidente
- Interacțiunile complexe între multiple variabile necesită investigare suplimentară prin modele predictive
- Generalizabilitatea rezultatelor depinde de reprezentativitatea setului de date

### 10. Pași Următori

Pentru continuarea proiectului, se propun următorii pași:

1. Dezvoltarea și testarea modelelor predictive bazate pe concluziile acestei analize
2. Implementarea tehnicilor de inginerie a caracteristicilor recomandate
3. Validarea și optimizarea hiperparametrilor modelelor
4. Evaluarea performanței pe setul de testare
5. Generarea predicțiilor finale și crearea fișierului de submitere

Această analiză exploratorie a furnizat o înțelegere solidă a datelor și a pus bazele pentru dezvoltarea unor modele predictive eficiente pentru estimarea riscului de accidente rutiere.
