import sys
import pandas as pd
import matplotlib.pyplot as plt

# имя файла можно передать аргументом: python process.py my_data.csv
fname = sys.argv[1] if len(sys.argv) > 1 else "telemetry.csv"

df = pd.read_csv(fname, encoding="utf-8")
total = len(df)
df = df[df["sensor_ok"] == 1]          # отбрасываем недостоверные строки

print("Всего строк:", total)
print("Количество достоверных отсчётов:", len(df))
print("Отброшено (отказ датчика):", total - len(df))
print(df.describe())
print("Стандартное отклонение напряжения, В:", round(df["voltage"].std(), 4))

t = df["time_ms"] / 1000.0             # перевод в секунды
plt.figure(figsize=(10, 4))
plt.plot(t, df["voltage"])
plt.axhline(3.0, color="red", linestyle="--", label="Порог 3,0 В")
plt.xlabel("Время, с")
plt.ylabel("Напряжение, В")
plt.title("Телеметрия с аналогового входа A0")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("telemetry_plot.png", dpi=150)
plt.show()