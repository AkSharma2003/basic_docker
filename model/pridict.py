import pickle
import pandas as pd


# import AI modle
with open('model/model.pkl','rb') as f:
    model=pickle.load(f)
    
# modleversion besicaly comming from mlFlow
model_version='1.0.0'

class_labels=model.classes_.tolist()

def predict_output(user_input:dict):
    input_df=pd.DataFrame([user_input])
    
    # predict the class
    predected_class=model.predict(input_df)[0]
    
    # get probabilities for all three classes
    probabilities=model.predict_proba(input_df)[0]
    confidance=max(probabilities)
    
    # create Maping :{class_name: probability}
    class_probs=dict(zip(class_labels,map(lambda p:round(p,4),probabilities)))
    
    return{
        "predicted_category":predected_class,
        "confidance":round(confidance,4),
        "class_probabilities":class_probs
    }