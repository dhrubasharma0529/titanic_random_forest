import joblib
import numpy as np
import os 
Base_dir = os.path.dirname(os.path.dirname(__file__))
print(Base_dir)
loaded_model_path = os.path.join(Base_dir,'loaded_models','all_loaded_models')
loaded_model =joblib.load(loaded_model_path)
print(loaded_model)
def predict_surival(input_data:list,loaded_model = loaded_model):
    sample_value = input_data
    
    sample_value_to_numpy = np.array(sample_value).reshape(1,-1)
    scaler = loaded_model.get('scaler')
    rf = loaded_model.get('random_forest_classifier')
    label_encoder = loaded_model.get('labelencoder')
    # print([sample_value_to_numpy[0,1]][0]) to get the whole value of male and female 
    sample_value_to_numpy[0,1] = label_encoder.transform([sample_value_to_numpy[0,1]])[0]
    scaled_sample_value = scaler.transform(sample_value_to_numpy)
    result = rf.predict(scaled_sample_value)
    label_mapping = {0:"Didnot survived the crash", 1:"Survived the crash"}
    final_result = label_mapping[result[0]]
    return {"result":final_result}


if __name__ == "__main__":
    sample_value = [3,1,22.0,1,0,7.2500]
    z = predict_surival(sample_value)
    print(z)

