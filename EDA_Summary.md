# Exploratory Data Analysis - Accident Risk Prediction

## Dataset Overview

- **Training samples**: 517,754 rows
- **Test samples**: 172,585 rows  
- **Features**: 13 (excluding ID column)
- **Target**: `accident_risk` (continuous, range: 0.0 - 1.0)
- **Problem Type**: **REGRESSION**

## Data Quality

✅ **No missing values** in either train or test datasets  
✅ **No duplicate rows**  
✅ **All IDs are unique**  
✅ **Well-balanced categorical features**

## Features

### Categorical Features (8)
1. **road_type**: highway, rural, urban (fairly balanced)
2. **lighting**: daylight, dim, night
3. **weather**: clear, foggy, rainy
4. **road_signs_present**: True/False (balanced)
5. **public_road**: True/False (balanced)
6. **time_of_day**: morning, afternoon, evening
7. **holiday**: True/False (balanced)
8. **school_season**: True/False (balanced)

### Numerical Features (4)
1. **num_lanes**: 1-4 lanes
2. **curvature**: 0.0-1.0 (continuous)
3. **speed_limit**: 25, 35, 45, 60, 70 mph
4. **num_reported_accidents**: 0-7 accidents

## Target Variable Analysis

- **Mean accident risk**: 0.352
- **Median**: 0.340
- **Std deviation**: 0.166
- **Distribution**: Slightly right-skewed with some high-risk outliers (up to 1.0)

## Key Findings

### 🔴 High-Risk Factors (Higher Accident Risk)

1. **Curvature** (Correlation: 0.544) ⭐ **STRONGEST PREDICTOR**
   - Higher curvature = much higher risk
   - Linear relationship with accident risk
   - Risk increases from ~0.22 at low curvature to ~0.47 at high curvature

2. **Speed Limit** (Correlation: 0.431) ⭐ **2nd STRONGEST PREDICTOR**
   - Higher speed limits correlate with higher risk
   - 70 mph roads have significantly higher risk

3. **Lighting Conditions**:
   - **Night**: 0.470 average risk (HIGHEST)
   - Daylight/Dim: 0.300 average risk (LOWEST)
   - Night driving shows 57% higher risk than daylight

4. **Weather Conditions**:
   - **Foggy**: 0.386 average risk (HIGHEST)
   - Rainy: 0.361
   - Clear: 0.310 (LOWEST)

5. **Road Type**:
   - **Urban**: 0.357 (slightly higher)
   - Rural: 0.350
   - Highway: 0.350

6. **Time of Day**:
   - **Evening**: Highest risk
   - Morning/Afternoon: Lower risk

7. **Number of Reported Accidents** (Correlation: 0.214):
   - Moderate positive correlation with risk

### 🟢 Low-Impact Factors

- **num_lanes**: Nearly zero correlation (-0.006) - NOT predictive
- **road_signs_present**: No difference in average risk
- **public_road**: Minimal impact
- **holiday**: Minimal impact
- **school_season**: Minimal impact

## Feature Interactions

### Critical Combinations:
1. **Night + Any Road Type**: Consistently highest risk (~0.47)
2. **Foggy Weather + Urban/Rural**: Risk ~0.39
3. **High Curvature + High Speed**: Compounding risk factors

## Insights for Modeling

### Features to Focus On:
1. ✅ **Curvature** - Most important numerical feature
2. ✅ **Speed Limit** - Strong predictor
3. ✅ **Lighting** - Critical categorical feature (especially night)
4. ✅ **Weather** - Important categorical feature (especially foggy)
5. ✅ **Num Reported Accidents** - Moderate predictor

### Features to Consider Dropping:
- ❌ **num_lanes** - Zero correlation with target
- ❓ **road_signs_present** - No impact on risk
- ❓ **public_road** - Minimal impact
- ❓ **holiday** - Minimal impact
- ❓ **school_season** - Minimal impact

### Feature Engineering Opportunities:
1. **Interaction features**:
   - `curvature * speed_limit` (high curvature + high speed)
   - `lighting_night * weather_foggy` (worst conditions)
   - `curvature * num_reported_accidents`

2. **Polynomial features**:
   - `curvature^2` or `curvature^3` (capture non-linear relationship)
   - `speed_limit^2`

3. **Binning**:
   - Group speed limits (low: 25-35, medium: 45, high: 60-70)
   - Curvature bins (straight, mild, moderate, sharp)

4. **Combined risk score**:
   - Aggregate dangerous conditions (night + foggy + high curvature)

## Recommended Modeling Approach

### Models to Try:
1. **Gradient Boosting** (XGBoost, LightGBM, CatBoost) - Best for capturing feature interactions
2. **Random Forest** - Good baseline, handles non-linear relationships
3. **Ridge/Lasso Regression** - Simple baseline with regularization
4. **Neural Networks** - For capturing complex interactions

### Evaluation Metric:
- Since this is regression, likely: **RMSE** or **MAE**
- Check competition/requirements for specific metric

### Cross-Validation Strategy:
- 5-fold or 10-fold CV
- Watch for overfitting given high correlation features

## Next Steps

1. ✅ **EDA Complete**
2. ⏭️ **Feature Engineering** - Create interaction and polynomial features
3. ⏭️ **Baseline Model** - Simple regression to establish benchmark
4. ⏭️ **Advanced Models** - Try XGBoost, LightGBM
5. ⏭️ **Hyperparameter Tuning** - Optimize best model
6. ⏭️ **Ensemble** - Combine multiple models
7. ⏭️ **Generate Predictions** - Create submission file

---

**Sample Submission Format**: Based on the provided sample, the submission should have:
- `id` column (from test set)
- `accident_risk` column (predicted values between 0.0 and 1.0)
