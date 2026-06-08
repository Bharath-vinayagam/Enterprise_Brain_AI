import google.generativeai as genai

genai.configure(
    api_key="AQ.Ab8RN6KARaRxFOMyOkCQ4EmMPER0l0YA3dBPVSWtyzzohipb2A"
)

for model in genai.list_models():
    print(model.name)