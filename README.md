# MTM Claims Demo App (Fixed)

This is the fixed version of the MTM Claims demo app.  
It includes safeguards against missing patient names and empty pharmacist lists.

## Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Cloud
1. Push to GitHub.
2. Create new app → point to `app.py`.
3. Open deployed link in browser (works on iPad too).
