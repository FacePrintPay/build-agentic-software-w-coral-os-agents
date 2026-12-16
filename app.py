from fastapi import FastAPI
app=FastAPI(title='build-agentic-software-w-coral-os-agents')
@app.get('/api/health')
def h(): return {'status':'ok','node':'build-agentic-software-w-coral-os-agents'}
