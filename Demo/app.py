import gradio as gr


def greet(name):
    return "Hello " + name + "!"

def convert_temperature(temperature, temperature_choice):
    try:
        if temperature is None or temperature_choice is None:
            return "Error: Please enter a temperature and select a conversion type."
        temp = float(temperature)
        if temperature_choice == "Celsius -> Fahrenheit":
            return f"{temp:.2f}°C = {(temp * 9/5) + 32:.2f}°F"
        elif temperature_choice == "Celsius -> Kelvin":
            return f"{temp:.2f}°C = {temp + 273.15:.2f}K"
        elif temperature_choice == "Fahrenheit -> Celsius":
            return f"{temp:.2f}°F = {(temp - 32) * 5/9:.2f}°C"
        elif temperature_choice == "Fahrenheit -> Kelvin":
            return f"{temp:.2f}°F = {(temp - 32) * 5/9 + 273.15:.2f}K"
        elif temperature_choice == "Kelvin -> Celsius":
            return f"{temp:.2f}K = {temp - 273.15:.2f}°C"
        elif temperature_choice == "Kelvin -> Fahrenheit":
            return f"{temp:.2f}K = {(temp - 273.15) * 9/5 + 32:.2f}°F"
    except ValueError:
        return "Error: Please enter a valid number for temperature."


with gr.Blocks() as demo:
    Title = gr.Markdown("## Temperature Converter")
    with gr.Row():
        with gr.Column():
            temperature = gr.Number(label="Temperature", placeholder="Enter temperature here...")
            temperature_choice = gr.Radio(choices=["Celsius -> Fahrenheit", "Celsius -> Kelvin", "Fahrenheit -> Celsius", "Fahrenheit -> Kelvin", "Kelvin -> Celsius", "Kelvin -> Fahrenheit"], label="Temperature")
            Convert = gr.Button("Convert")
            error_output = gr.Textbox(label="Error", visible=False, placeholder="Error messages will appear here...")

        with gr.Column(): 
            output = gr.Textbox(label="Temperature", placeholder="Converted temperature will appear here...")

    Convert.click(fn=convert_temperature, inputs=[temperature, temperature_choice], outputs=output, api_name="convert")    

demo.launch()