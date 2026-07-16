from fastapi import FastAPI
from fastapi.responses import JSONResponse
from schema.user_input import userInput
from model.pridict import model_version,model,predict_output
from schema.predection_response import predectionResponse



app=FastAPI()

# human readable
@app.get('/')
def hime():
    return {'message':'Insurance premium prediction api'}

# machin readable
@app.get('/health')
def health_cheak():
    return{
        'status':'ok',
        'version':model_version,
        'model_loaded': model is not None
    }

@app.post('/predict',response_model=predectionResponse)
def predict_premium(data:userInput):
    user_input={
        'bmi':data.bmi,
        'age_group':data.age_group,
        'lifestyle_risk':data.lifestyle_risk,
        'city_tier':data.city_tier,
        'income_lpa':data.income_lpa,
        'occupation':data.ocupation
    }
    
    try:
        prediction=predict_output(user_input)
        return JSONResponse(status_code=200,content={'response':prediction})
    except Exception as e:
        return JSONResponse(status_code=500, content=str(e))
    