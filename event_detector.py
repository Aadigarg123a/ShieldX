from fastapi import FastAPI
app=FastAPI(title='ShieldX')

@app.get('/')
def root(): return {'message':'ShieldX API running'}
