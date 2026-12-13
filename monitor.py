from datetime import datetime
from pathlib import Path
import platform
import socket
import time
import psutil


def get_main_ip():
  try:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
      s.connect(("8.8.8.8", 80))
      return s.getsockname()[0]
  except OSError:
    return socket.gethostbyname(socket.gethostname())


def analyze_directory(target_dir: Path):
  extensions = [".txt", ".py", ".pdf", ".jpg"]
  counts = {ext: 0 for ext in extensions}
  total_tracked = 0

  if target_dir.exists() and target_dir.is_dir():
    for entry in target_dir.iterdir():
      if entry.is_file():
        total_tracked += 1
        ext = entry.suffix.lower()
        if ext in counts:
          counts[ext] += 1

  percentages = {}
  for ext in extensions:
    if total_tracked > 0:
      percentages[ext] = round((counts[ext] / total_tracked) * 100, 1)
    else:
      percentages[ext] = 0.0
  return counts, percentages, total_tracked


def format_top_process(proc_dict, metric_key, unit):
  if not proc_dict:
    return "Aucun processus disponible"
  return (
      f"{proc_dict['name']} (PID {proc_dict['pid']}) : "
      f"{proc_dict[metric_key]} {unit}"
  )


def main():
  # --- 1. Informations système et réseau ---
  machine = socket.gethostname()
  version = platform.platform()
  users_count = len(psutil.users())
  ip = get_main_ip()

  boot_timestamp = psutil.boot_time()
  boot_time_str = datetime.fromtimestamp(boot_timestamp).strftime(
      "%Y-%m-%d %H:%M:%S"
  )
  uptime_min = int((time.time() - boot_timestamp) // 60)

  # --- 2. Informations CPU ---
  coeurs = psutil.cpu_count(logical=True)
  freq = psutil.cpu_freq()
  cpu_freq_mhz = round(freq.current, 1) if (freq and freq.current) else 0.0
  cpu = psutil.cpu_percent(interval=1)

  # --- 3. Informations mémoire ---
  ram_vm = psutil.virtual_memory()
  ram = ram_vm.percent
  ram_total_gb = round(ram_vm.total / (1024**3), 2)
  ram_used_gb = round(ram_vm.used / (1024**3), 2)

  # --- 4. Collecte des processus (CPU % et RAM %) ---
  for proc in psutil.process_iter():
    try:
      proc.cpu_percent(interval=None)
    except (psutil.NoSuchProcess, psutil.AccessDenied):
      pass

  time.sleep(0.5)

  procs = []
  for proc in psutil.process_iter(["pid", "name", "memory_percent"]):
    try:
      cpu_proc = round(proc.cpu_percent(interval=None), 1)
      mem_proc = round(proc.info["memory_percent"] or 0.0, 1)
      procs.append({
          "pid": proc.info["pid"],
          "name": proc.info["name"],
          "cpu_percent": cpu_proc,
          "memory_percent": mem_proc,
      })
    except (psutil.NoSuchProcess, psutil.AccessDenied):
      pass

  top3_ram = sorted(procs, key=lambda x: x["memory_percent"], reverse=True)[:3]
  top3_cpu = sorted(procs, key=lambda x: x["cpu_percent"], reverse=True)[:3]

  # --- 5. Analyse de fichiers ---
  target_dir = Path.home() / "Documents"
  if not target_dir.exists():
    target_dir = Path.home()

  file_counts, file_percentages, total_files = analyze_directory(target_dir)

  # --- 6. Préparation des variables pour template.html ---
  context = {
      "hostname": machine,
      "os_version": version,
      "boot_time": boot_time_str,
      "uptime_minutes": uptime_min,
      "users_count": users_count,
      "cpu_cores": coeurs,
      "cpu_freq_mhz": cpu_freq_mhz,
      "cpu_percent": cpu,
      "ram_used_gb": ram_used_gb,
      "ram_total_gb": ram_total_gb,
      "ram_percent": ram,
      "ip_address": ip,
      "top_ram_1": format_top_process(
          top3_ram[0] if len(top3_ram) > 0 else None, "memory_percent", "%"
      ),
      "top_ram_2": format_top_process(
          top3_ram[1] if len(top3_ram) > 1 else None, "memory_percent", "%"
      ),
      "top_ram_3": format_top_process(
          top3_ram[2] if len(top3_ram) > 2 else None, "memory_percent", "%"
      ),
      "top_cpu_1": format_top_process(
          top3_cpu[0] if len(top3_cpu) > 0 else None, "cpu_percent", "%"
      ),
      "top_cpu_2": format_top_process(
          top3_cpu[1] if len(top3_cpu) > 1 else None, "cpu_percent", "%"
      ),
      "top_cpu_3": format_top_process(
          top3_cpu[2] if len(top3_cpu) > 2 else None, "cpu_percent", "%"
      ),
      "watched_dir": str(target_dir),
      "total_files": total_files,
      "txt_count": file_counts[".txt"],
      "txt_percent": file_percentages[".txt"],
      "py_count": file_counts[".py"],
      "py_percent": file_percentages[".py"],
      "pdf_count": file_counts[".pdf"],
      "pdf_percent": file_percentages[".pdf"],
      "jpg_count": file_counts[".jpg"],
      "jpg_percent": file_percentages[".jpg"],
      "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
  }

  # --- 7. Génération de index.html ---
  base_dir = Path(__file__).resolve().parent
  template_path = base_dir / "template.html"
  output_path = base_dir / "index.html"

  html_content = template_path.read_text(encoding="utf-8")
  for key, value in context.items():
    html_content = html_content.replace(f"{{{{{key}}}}}", str(value))
    html_content = html_content.replace(f"{{{{ {key} }}}}", str(value))

  output_path.write_text(html_content, encoding="utf-8")
  print(f"Monitoring terminé. Fichier généré : {output_path}")


if __name__ == "__main__":
  main()