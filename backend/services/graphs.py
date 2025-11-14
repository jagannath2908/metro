import matplotlib.pyplot as plt
import io, base64

def create_ridership_graph(history):
    plt.figure(figsize=(5,3))
    plt.plot(history)
    plt.title("Ridership Trend")
    plt.xlabel("Time")
    plt.ylabel("Riders")

    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    buf.seek(0)

    return "data:image/png;base64," + base64.b64encode(buf.read()).decode()
