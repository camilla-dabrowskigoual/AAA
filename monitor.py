from datetime import datetime
from pathlib import Path
import platform
import socket
import time
import psutil

EXTRA_EXTENSIONS = [
    ".jpg",
    ".pdf",
    ".py",
    ".txt",
    ".js",
    ".mp3",
    ".mp4",
    ".docx",
    ".html",
    ".css",
    ".png",
    ".xlsx",
]


def get_main_ip():
  try:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
      s.connect(("8.8.8.8", 80))
      return s.getsockname()[0]
  except OSError:
    try:
      return socket.gethostbyname(socket.gethostname())
    except OSError:
      return "127.0.0.1"


def get_load_average():
  try:
    load1, load5, load15 = psutil.getloadavg()
    return round(load1, 2), round(load5, 2), round(load15, 2)
  except (AttributeError, OSError):
    return 0.0, 0.0, 0.0


def analyze_directory(target_dir: Path):
  extensions = [".txt", ".py", ".pdf", ".jpg"]
  counts = {ext: 0 for ext in extensions}
  total_tracked = 0

  if target_dir.exists() and target_dir.is_dir():
    for entry in target_dir.iterdir():
      try:
        if entry.is_file():
          total_tracked += 1
          ext = entry.suffix.lower()
          if ext in counts:
            counts[ext] += 1
      except OSError:
        continue

  percentages = {}
  for ext in extensions:
    if total_tracked > 0:
      percentages[ext] = round((counts[ext] / total_tracked) * 100, 1)
    else:
      percentages[ext] = 0.0
  return counts, percentages, total_tracked


def analyze_directory_deep(target_dir: Path):
  ext_counts = {ext: 0 for ext in EXTRA_EXTENSIONS}
  ext_sizes_bytes = {ext: 0 for ext in EXTRA_EXTENSIONS}
  subfolders = []
  file_sizes = []

  if target_dir.exists() and target_dir.is_dir():
    try:
      subfolders = [str(p) for p in target_dir.rglob("*/")]
    except OSError:
      subfolders = []

    for entry in target_dir.rglob("*"):
      try:
        if entry.is_file():
          size_bytes = entry.stat().st_size
          file_sizes.append((size_bytes, str(entry)))

          ext = entry.suffix.lower()
          if ext in ext_counts:
            ext_counts[ext] += 1
            ext_sizes_bytes[ext] += size_bytes
      except (OSError, PermissionError):
        continue

  ext_sizes_gb = {
      ext: round(size_bytes / (10**9), 4)
      for ext, size_bytes in ext_sizes_bytes.items()
  }
  file_sizes.sort(reverse=True)
  top3_largest = [
      {"path": path, "size_gb": round(size_bytes / (10**9), 4)}
      for size_bytes, path in file_sizes[:3]
  ]

  return {
      "subfolders": subfolders,
      "ext_counts": ext_counts,
      "ext_sizes_gb": ext_sizes_gb,
      "top3_largest": top3_largest,
  }


def format_top_process(proc_dict, metric_key, unit):
  if not proc_dict:
    return "Aucun processus disponible"
  return (
      f"{proc_dict['name']} (PID {proc_dict['pid']}) : "
      f"{proc_dict[metric_key]} {unit}"
  )


def format_top_file(file_info):
  if not file_info:
    return "Aucun fichier disponible"
  return f"{file_info['path']} : {file_info['size_gb']} GB"


def main():
  # --- 1. Informations système et réseau ---
  machine = socket.gethostname()
  version = platform.platform()
  users_count = len(psutil.users())
  ip = get_main_ip()
  load1, load5, load15 = get_load_average()

  boot_timestamp = psutil.boot_time()
  boot_time_str = datetime.fromtimestamp(boot_timestamp).strftime(
      "%Y-%m-%d %H:%M:%S"
  )
  uptime_min = int((time.time() - boot_timestamp) // 60)

  # --- 2. Informations CPU ---
  physical_cores = psutil.cpu_count(logical=False) or 0
  logical_cores = psutil.cpu_count(logical=True) or 0
  coeurs = logical_cores
  freq = psutil.cpu_freq()
  cpu_freq_mhz = round(freq.current, 1) if (freq and freq.current) else 0.0
  cpu = psutil.cpu_percent(interval=1)
  percpu_usage = psutil.cpu_percent(interval=0.5, percpu=True)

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

  # --- 5. Analyse de fichiers (simple + avancée récursive) ---
  target_dir = Path.home() / "Documents"
  if not target_dir.exists():
    target_dir = Path.home()

  file_counts, file_percentages, total_files = analyze_directory(target_dir)
  deep_data = analyze_directory_deep(target_dir)
  top3_files = deep_data["top3_largest"]

  # --- 6. Préparation des variables pour template.html ---
  context = {
      "hostname": machine,
      "os_version": version,
      "boot_time": boot_time_str,
      "uptime_minutes": uptime_min,
      "users_count": users_count,
      "cpu_cores": coeurs,
      "physical_cores": physical_cores,
      "logical_cores": logical_cores,
      "percpu_usage": percpu_usage,
      "cpu_freq_mhz": cpu_freq_mhz,
      "cpu_percent": cpu,
      "load1": load1,
      "load5": load5,
      "load15": load15,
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
      "subfolders_count": len(deep_data["subfolders"]),
      "total_files": total_files,
      "txt_count": file_counts[".txt"],
      "txt_percent": file_percentages[".txt"],
      "py_count": file_counts[".py"],
      "py_percent": file_percentages[".py"],
      "pdf_count": file_counts[".pdf"],
      "pdf_percent": file_percentages[".pdf"],
      "jpg_count": file_counts[".jpg"],
      "jpg_percent": file_percentages[".jpg"],
      "deep_jpg_count": deep_data["ext_counts"][".jpg"],
      "deep_pdf_count": deep_data["ext_counts"][".pdf"],
      "deep_py_count": deep_data["ext_counts"][".py"],
      "deep_txt_count": deep_data["ext_counts"][".txt"],
      "deep_js_count": deep_data["ext_counts"][".js"],
      "deep_mp3_count": deep_data["ext_counts"][".mp3"],
      "deep_mp4_count": deep_data["ext_counts"][".mp4"],
      "deep_docx_count": deep_data["ext_counts"][".docx"],
      "deep_html_count": deep_data["ext_counts"][".html"],
      "deep_css_count": deep_data["ext_counts"][".css"],
      "deep_png_count": deep_data["ext_counts"][".png"],
      "deep_xlsx_count": deep_data["ext_counts"][".xlsx"],
      "size_jpg_gb": deep_data["ext_sizes_gb"][".jpg"],
      "size_pdf_gb": deep_data["ext_sizes_gb"][".pdf"],
      "size_py_gb": deep_data["ext_sizes_gb"][".py"],
      "size_txt_gb": deep_data["ext_sizes_gb"][".txt"],
      "size_js_gb": deep_data["ext_sizes_gb"][".js"],
      "size_mp3_gb": deep_data["ext_sizes_gb"][".mp3"],
      "size_mp4_gb": deep_data["ext_sizes_gb"][".mp4"],
      "size_docx_gb": deep_data["ext_sizes_gb"][".docx"],
      "size_html_gb": deep_data["ext_sizes_gb"][".html"],
      "size_css_gb": deep_data["ext_sizes_gb"][".css"],
      "size_png_gb": deep_data["ext_sizes_gb"][".png"],
      "size_xlsx_gb": deep_data["ext_sizes_gb"][".xlsx"],
      "top_file_1": format_top_file(
          top3_files[0] if len(top3_files) > 0 else None
      ),
      "top_file_2": format_top_file(
          top3_files[1] if len(top3_files) > 1 else None
      ),
      "top_file_3": format_top_file(
          top3_files[2] if len(top3_files) > 2 else None
      ),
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