import gradio as gr
import httpx
import pandas as pd

# Use the trailing slash to match your router prefix
SPECIES_API_URL = "http://127.0.0.1:8000/species/"
BIRDS_API_URL = "http://127.0.0.1:8000/birds/"
SIGHTINGS_API_URL = "http://127.0.0.1:8000/birdspotting/"
CONSERVATION_STATUSES = ["Least Concern", "Near Threatened", "Vulnerable", "Endangered", "Critically Endangered", "Extinct in the Wild", "Extinct"]
BIRD_FAMILIES = ["Accipitridae", "Anatidae", "Columbidae", "Fringillidae", "Laridae", "Paridae", "Passeridae", "Strigidae"]

def fetch_species_data(filter_status=None):
    try:
        r = httpx.get(SPECIES_API_URL, follow_redirects=True)
        r.raise_for_status()
        data = r.json()
        
        if not data:
            return pd.DataFrame(columns=["id", "name", "scientific_name", "family", "conservation_status", "wingspan_cm"])
            
        df = pd.DataFrame(data)
        
        if filter_status and filter_status != "All":
            df = df[df["conservation_status"] == filter_status]
            
        column_order = ["id", "name", "scientific_name", "family", "conservation_status", "wingspan_cm"]
        existing_cols = [c for c in column_order if c in df.columns]
        return df[existing_cols]
        
    except Exception as e:
        print(f"Fetch Error: {e}")
        return pd.DataFrame(columns=["id", "name", "scientific_name", "family", "conservation_status", "wingspan_cm"])

def create_species(name, scientific_name, conservation_status, family, wingspan_cm):
    payload = {
        "name": name,
        "scientific_name": scientific_name,
        "family": family,
        "conservation_status": conservation_status,
        "wingspan_cm": float(wingspan_cm) 
    }
    try:
        r = httpx.post(SPECIES_API_URL, json=payload, follow_redirects=True)
        if r.status_code not in [200, 201]:
            print(f"Backend error: {r.text}")
        r.raise_for_status()
    except Exception as e:
        print(f"Create Error: {e}")
        
    return fetch_species_data()

def fetch_birds_data():
    try:
        r = httpx.get(BIRDS_API_URL, follow_redirects=True)
        r.raise_for_status()
        data = r.json()
        
        

        if not data:
            return pd.DataFrame(columns=["id", "nickname", "ring_code", "age", "species_id"])
            
        df = pd.DataFrame(data)
        column_order = ["id", "nickname", "ring_code", "age", "species_id"]
        existing_cols = [c for c in column_order if c in df.columns]
        return df[existing_cols]
        
    except Exception as e:
        print(f"Fetch Error: {e}")
        return pd.DataFrame(columns=["id", "nickname", "ring_code", "age", "species"])
    
def create_bird(nickname, ring_code, age, species_id):
    payload = {
        "nickname": nickname,
        "ring_code": ring_code,
        "age": int(age),
        "species_id": int(species_id)
    }
    try:
        r = httpx.post(BIRDS_API_URL, json=payload, follow_redirects=True)
        if r.status_code not in [200, 201]:
            print(f"Backend error: {r.text}")
        r.raise_for_status()
    except Exception as e:
        print(f"Create Error: {e}")
        
    return fetch_birds_data()

def fetch_sightings_data():
    try:
        r = httpx.get(SIGHTINGS_API_URL, follow_redirects=True)
        r.raise_for_status()
        data = r.json()
        
        if not data:
            return pd.DataFrame(columns=["id", "bird", "spotted_at", "location", "observer_name", "notes"])
            
        df = pd.DataFrame(data)
        column_order = ["id", "bird", "spotted_at", "location", "observer_name", "notes"]
        existing_cols = [c for c in column_order if c in df.columns]
        return df[existing_cols]
    except Exception as e:
        print(f"Fetch Error: {e}")
        return pd.DataFrame(columns=["id", "bird", "spotted_at", "location", "observer_name", "notes"])
    
def create_sighting(bird_id, spotted_at, location, observer_name, notes):
    payload = {
        "bird_id": int(bird_id),
        "spotted_at": spotted_at,
        "location": location,
        "observer_name": observer_name,
        "notes": notes
    }
    try:
        r = httpx.post(SIGHTINGS_API_URL, json=payload, follow_redirects=True)
        if r.status_code not in [200, 201]:
            print(f"Backend error: {r.text}")
        r.raise_for_status()
    except Exception as e:
        print(f"Create Error: {e}")
        
    return fetch_sightings_data()

with gr.Blocks() as demo:
    gr.Markdown("# 🦅 Bird API Integration")
    
    with gr.Tab("Species"):
        with gr.Row():
            filter_dropdown = gr.Dropdown(label="Filter", choices=["All"] + CONSERVATION_STATUSES, value="All")
            refresh_btn = gr.Button("🔄 Refresh Data")

        output_birds = gr.Dataframe(value=fetch_species_data(), interactive=False)

        gr.Markdown("### Add New Species")
        with gr.Row():
            in_name = gr.Textbox(label="Common Name") 
            in_sci = gr.Textbox(label="Scientific Name")
        with gr.Row():
            in_status = gr.Dropdown(label="Conservation Status", choices=CONSERVATION_STATUSES, value="Least Concern")
            in_family = gr.Dropdown(label="Family", choices=BIRD_FAMILIES, allow_custom_value=True, filterable=True)
            in_span = gr.Number(label="Wingspan (cm)", value=50, minimum=1, step=5)
            
        submit_btn = gr.Button("Add Species", variant="primary")

        # Event listeners
        refresh_btn.click(fn=fetch_species_data, inputs=[filter_dropdown], outputs=output_birds)
        filter_dropdown.change(fn=fetch_species_data, inputs=[filter_dropdown], outputs=output_birds)
        
        submit_btn.click(
            fn=create_species, 
            inputs=[in_name, in_sci, in_status, in_family, in_span], 
            outputs=output_birds
        )
    
    with gr.Tab("Birds"):
#        with gr.Row():
        refresh_btn = gr.Button("🔄 Refresh Data")
            #event listener for refresh button in About tab
        refresh_btn.click(fn=fetch_species_data, inputs=[filter_dropdown], outputs=output_birds)

#        with gr.Row():
        gr.Markdown("### Bird Data")
        output_birds = gr.Dataframe(value=fetch_birds_data(), interactive=False)


demo.launch()