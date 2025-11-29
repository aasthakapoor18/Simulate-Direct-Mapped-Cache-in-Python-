
from tkinter import *

# ---------------------- CORE LOGIC -------------------------
def direct_mapped(cache_lines, accesses):
    cache = [-1] * cache_lines
    hits, misses = 0, 0
    log = []

    for block in accesses:
        index = block % cache_lines
        if cache[index] == block:
            hits += 1
            log.append(f"Access {block} → HIT (Line {index})")
        else:
            misses += 1
            log.append(f"Access {block} → MISS (Stored in Line {index})")
            cache[index] = block

    return hits, misses, cache, log


# ---------------------- GUI FUNCTION -----------------------
def run_simulation():
    try:
        cache_lines = int(lines_entry.get())
        accesses = list(map(int, access_entry.get().split()))

        hits, misses, cache, log = direct_mapped(cache_lines, accesses)
        hit_ratio = hits / len(accesses)

        # Format the result text
        result = "\n".join(log)
        result += f"\n\nFinal Cache Content: {cache}"
        result += f"\nTotal Accesses: {len(accesses)}"
        result += f"\nHits: {hits}"
        result += f"\nMisses: {misses}"
        result += f"\nHit Ratio: {hit_ratio:.2f}"

        result_label.config(text=result)
    except:
        result_label.config(text="❌ Invalid input! Please enter integers only.")


# ---------------------- GUI DESIGN -------------------------
root = Tk()
root.title("Direct-Mapped Cache Simulator")
root.geometry("650x600")
root.config(bg="lightyellow")

Label(root, text="DIRECT-MAPPED CACHE SIMULATION", font=("Arial", 16, "bold"), bg="lightyellow", fg="darkblue").pack(pady=15)

Label(root, text="Enter Number of Cache Lines:", bg="lightyellow", font=("Arial", 12)).pack()
lines_entry = Entry(root, width=20, font=("Arial", 12))
lines_entry.pack(pady=5)

Label(root, text="Enter Memory Block Access Sequence (space-separated):", bg="lightyellow", font=("Arial", 12)).pack()
access_entry = Entry(root, width=40, font=("Arial", 12))
access_entry.pack(pady=5)

Button(root, text="Run Simulation", command=run_simulation, bg="lightgreen", font=("Arial", 12, "bold"), padx=10, pady=5).pack(pady=10)

Label(root, text="Result:", bg="lightyellow", font=("Arial", 12, "bold")).pack()
result_label = Label(root, text="", bg="white", font=("Consolas", 11), justify=LEFT, anchor="w", width=80, height=20, relief=SUNKEN, wraplength=600)
result_label.pack(pady=10)

root.mainloop()
