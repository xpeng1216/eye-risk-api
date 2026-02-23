def predict_risk(age, diabetes):
    risk = 0.05
    
    if age > 70:
        risk += 0.15
    if diabetes:
        risk += 0.20
        
    return risk


print(predict_risk(75, True))