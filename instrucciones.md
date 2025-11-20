# Proyecto Final (Python): Mi Propio Sistema Operativo – Simulador

## 0) Objetivo
- Construir, en Python, un simulador didáctico de SO que muestre:
  - Planificación de procesos
  - Gestión de memoria (paginación y reemplazo)
  - E/S con interrupciones
  - Sistema de archivos mínimo con permisos
  - Controles básicos de seguridad
- El público de Demo Day podrá ver cómo decide el SO.

## 1) Stack, estructura y reglas
### Requisitos técnicos
- Python 3.10+
- Librerías estándar: `dataclasses`, `queue`, `heapq`, `typing`, `enum`, `time`, `json`, `hashlib`, `argparse`.
- Opcional: `matplotlib` para gráficos de Gantt/estadísticas.

### Estructura del repo
```text
/so-sim/
  README.md
  demo_day.md                   # Guion de la demo (3–5 min)
  requirements.txt
  src/
    __init__.py
    core/
      cpu.py                    # “Clock” y ejecución por ticks
      scheduler.py              # FIFO / RR / SJF / Prioridades
      process.py                # PCB, estados, transición
      interrupts.py             # Cola de IRQs
    memory/
      mem.py                    # Páginas, marcos, TLB (opcional)
      pager.py                  # LRU / FIFO / Clock
    io/
      devices.py                # Dispositivo genérico y DMA simulado
    fs/
      vfs.py                    # Árbol, nodos tipo inodo, permisos
      storage.py                # Persistencia JSON (opcional)
    sec/
      auth.py                   # Usuarios, autenticación, ACL
      crypto.py                 # Hash de integridad (sha256)
    ui/
      cli.py                    # Menú para correr escenarios
      viz.py                    # (opcional) Gantt y métricas
  tests/
    test_scheduler.py
    test_memory.py
    test_fs.py
```

### Estados y conceptos mínimos
- Procesos: `NEW → READY → RUNNING → (BLOCKED por E/S) → READY → TERMINATED` (incluye tiempos de llegada, ráfagas CPU/E/S).
- Memoria: espacio virtual por proceso, paginación por demanda, fallos de página, reemplazo LRU.
- E/S: dispositivos que generan interrupciones; modo “programado” vs “DMA” (simulado).
- FS: directorios/archivos, permisos `rwx` por usuario y grupo; operaciones `create/read/write/delete`.
- Seguridad: usuarios, autenticación básica y verificación de integridad (hash) al cargar procesos/archivos.

- Relación con el libro: procesos/planificación (Cap. 3), memoria virtual y reemplazo (Cap. 4), E/S e interrupciones (Cap. 5), sistema de archivos y control de acceso (Cap. 6).

## 2) Entregables
- Código (estructura anterior).
- Manual técnico (5–10 págs.): arquitectura, decisiones, complejidad, límites, referencias al libro (capítulos).
- Guion Demo Day (`demo_day.md`): 3–5 minutos con “escenarios botón”.
- Pruebas (pytest o simple runner): confirman planificador, fallos de página, permisos FS.

## 3) Cronograma y pasos (semana a semana)
### Semana 1 — Fundaciones & PCB
- Paso 1.1 Definir `Process` (PCB):
  - Campos: `pid`, `arrival_time`, `bursts=[(CPU, E/S, ...)]`, `priority`, `user`, `state`.
  - Métodos: `next_cpu_burst()`, `needs_io()`, `io_time()`.
- Paso 1.2 Definir máquina de estados de procesos y un clock por “ticks” en `cpu.py`.
- Resultado: lista de procesos entra al sistema y cambia de estado con el tiempo (cola READY/RUNNING/BLOCKED).

### Semana 2 — Planificador (Cap. 3)
- Paso 2.1 Implementar FIFO y Round Robin (quantum configurable).
- Paso 2.2 Agregar SJF (no expropiativo) y Prioridades (con envejecimiento simple).
- Paso 2.3 Métricas: tiempo de espera, turnaround, uso de CPU, Gantt (opcional).
- Objetivo: mostrar efectos de los algoritmos en espera/turnaround durante la demo.

### Semana 3 — Memoria virtual (Cap. 4)
- Paso 3.1 Modelo de paginación por demanda: cada proceso tiene páginas virtuales; el sistema tiene N marcos físicos.
- Paso 3.2 Al acceder a una página no cargada → page fault → cargar y, si no hay marcos libres, aplicar reemplazo LRU (o FIFO/Clock).
- Paso 3.3 Contabilizar tasa de fallos y tiempo extra por fallo. (Opc.) TLB con aciertos/fallos.
- Objetivo: demostrar la ilusión de memoria grande y cómo los algoritmos de reemplazo afectan el rendimiento.

### Semana 4 — E/S e interrupciones (Cap. 5)
- Paso 4.1 `Device` con modos: Programmed I/O (bloquea proceso más tiempo) vs DMA (menos bloqueo, IRQ al terminar).
- Paso 4.2 Cola de interrupciones: al terminar E/S, encolar IRQ; el “kernel” despacha el ISR que mueve proceso de `BLOCKED → READY`.
- Objetivo: mostrar cómo interrupciones mejoran el uso de CPU frente a espera activa.

### Semana 5 — Sistema de archivos + Seguridad (Cap. 6 y 8)
- Paso 5.1 `vfs.py`: árbol de directorios; `VNode` (tipo dir/file), metadatos estilo inodo (owner, group, permisos `rwx`).
- Paso 5.2 Operaciones: `mkdir`, `create`, `read`, `write`, `delete`, con verificación de permisos por usuario/proceso.
- Paso 5.3 `auth.py`: alta de usuarios, login (simple), identidad asociada a cada proceso.
- Paso 5.4 `crypto.py`: `sha256(file_bytes)` para integridad; opcional, “firmar” binarios simulados antes de cargarlos.
- Nota para la demo: proteger la info y aplicar principios del libro (Cap. 8).

### Semana 6 — Integración, pruebas y Demo Day
- Paso 6.1 `cli.py` con escenarios prediseñados:
  - Escenario A (Planificación): muchos procesos cortos + uno largo → comparar FIFO vs RR vs SJF.
  - Escenario B (Memoria): marcos escasos → subida de fallos de página con LRU vs FIFO.
  - Escenario C (E/S): mismo workload con E/S programada vs DMA.
  - Escenario D (FS+Seguridad): usuario `alice` sin permisos intenta leer un archivo de `root` (falla); tras cambiar permisos, funciona.
- Paso 6.2 `viz.py` (opcional): diagrama Gantt; gráficos de fallos de página y uso de CPU.
- Paso 6.3 Ensayo de guion (3–5 min) con “clics” mínimos.

## 4) Guion de Demo Day (3–5 min)
- Qué es un SO en una frase: administrar CPU, memoria, E/S y archivos para los programas.
- Botón 1: Planificador (ver Gantt y métricas).
- Botón 2: Memoria (fallos de página suben/bajan al cambiar reemplazo).
- Botón 3: E/S (esperas vs interrupciones DMA).
- Botón 4: FS + permisos (acceso denegado/permitido) + integridad hash.
- Cierre: lo que aprendimos y conexión con el libro (cap. 3–6, 8).

## 5) Criterios de evaluación (rúbrica)
- Integración de temas (30%): CPU + Memoria + E/S + FS + Seguridad (mín. 4).
- Funcionalidad (25%): los escenarios corren y muestran métricas/efectos claros.
- Claridad didáctica (20%): guion breve, visualizaciones útiles, lenguaje para público no técnico.
- Calidad técnica (15%): diseño modular, pruebas básicas, manejo de errores.
- Documentación (10%): manual con arquitectura, decisiones y relación con capítulos.

## 6) Plantillas de código (mínimas)
### PCB & estados
```python
# src/core/process.py
from dataclasses import dataclass, field
from enum import Enum, auto

class PState(Enum):
    NEW = auto(); READY = auto(); RUNNING = auto()
    BLOCKED = auto(); TERMINATED = auto()

@dataclass
class Process:
    pid: int
    arrival_time: int
    bursts: list[int]               # alterna CPU/E/S, empieza con CPU
    priority: int = 0
    user: str = "alice"
    state: PState = PState.NEW
    remaining_cpu: int = 0
    idx: int = 0                    # índice en bursts

    def next_cpu_burst(self) -> int:
        return self.bursts[self.idx] if self.idx < len(self.bursts) else 0

    def consume_cpu_tick(self):
        if self.remaining_cpu > 0:
            self.remaining_cpu -= 1
```

### Planificador RR
```python
# src/core/scheduler.py
from collections import deque

class RoundRobin:
    def __init__(self, quantum=4):
        self.q = deque(); self.quantum = quantum; self.slice = 0

    def add(self, p): self.q.append(p)

    def next(self):
        if not self.q: return None
        if self.slice == 0: self.cur = self.q.popleft(); self.slice = self.quantum
        self.slice -= 1
        return self.cur

    def preempt_if_needed(self, finished=False):
        if finished:
            self.slice = 0; return
        if self.slice == 0 and self.cur:
            self.q.append(self.cur)
```

### Memoria: reemplazo LRU (esqueleto)
```python
# src/memory/pager.py
from collections import OrderedDict

class LRUFrames:
    def __init__(self, n_frames):
        self.n = n_frames
        self.frames = OrderedDict()  # page->proc

    def access(self, proc, page):
        hit = page in self.frames and self.frames[page] == proc
        if hit:
            self.frames.move_to_end(page)
            return True, None

        # fallo de página
        evicted = None
        if len(self.frames) >= self.n:
            evicted, _ = self.frames.popitem(last=False)
        self.frames[page] = proc
        return False, evicted
```

### FS con permisos simples
```python
# src/fs/vfs.py
class PermissionError(Exception): ...

class VNode:
    def __init__(self, name, owner="root", is_dir=False, mode="rwxr-x---"):
        self.name = name
        self.owner = owner
        self.is_dir = is_dir
        self.mode = mode
        self.children = {} if is_dir else None
        self.data = b"" if not is_dir else None

    def can_read(self, user):
        return "r" in self.mode[:3] if user == self.owner else "r" in self.mode[3:6]
```

### Integridad
```python
# src/sec/crypto.py
import hashlib

def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()
```

## 7) Extensiones (para equipos con tiempo extra)
- TLB con tasa de aciertos.
- Prioridades con envejecimiento medido.
- FS persistente (JSON) y cuotas por usuario.
- Planificador de disco (LOOK/SCAN) dentro de `io/`.
- Auditoría de eventos de seguridad.

## 8) Tips para un Demo Day memorable
- Slider para cambiar de FIFO → RR → SJF y ver el Gantt.
- Checkbox “pocos marcos” para disparar fallos de página.
- Switch “DMA ON/OFF” para E/S.
- Prompt que muestre “Access denied” vs “OK” al leer archivos ajenos.
- Título grande: “¿Cómo decide un sistema operativo?” y 3 métricas: `%CPU`, fallos de página, tiempo de espera.