import streamlit as st
from datetime import date

st.set_page_config(page_title="To-Do List Harian", page_icon="✅")

# ---------- Inisialisasi session state ----------
if "tasks" not in st.session_state:
    st.session_state.tasks = []      # daftar tugas: list of dict
if "next_id" not in st.session_state:
    st.session_state.next_id = 1     # penghitung ID unik


# ---------- Fungsi (callback) ----------
def add_task():
    text = st.session_state.new_task.strip()
    if not text:
        return
    st.session_state.tasks.append(
        {
            "id": st.session_state.next_id,
            "text": text,
            "priority": st.session_state.new_priority,
            "done": False,
        }
    )
    st.session_state.next_id += 1
    st.session_state.new_task = ""   # kosongkan input


def toggle_task(task_id):
    for t in st.session_state.tasks:
        if t["id"] == task_id:
            t["done"] = not t["done"]
            break


def delete_task(task_id):
    st.session_state.tasks = [
        t for t in st.session_state.tasks if t["id"] != task_id
    ]


def clear_done():
    st.session_state.tasks = [t for t in st.session_state.tasks if not t["done"]]


# ---------- Tampilan ----------
st.title("✅ To-Do List Harian")
st.caption(f"Hari ini: {date.today().strftime('%d-%m-%Y')}")

# Form tambah tugas
col_input, col_prio = st.columns([3, 1])
with col_input:
    st.text_input(
        "Tugas baru",
        key="new_task",
        placeholder="Contoh: Belajar Python 1 jam",
        on_change=add_task,
        label_visibility="collapsed",
    )
with col_prio:
    st.selectbox(
        "Prioritas",
        ["Tinggi", "Sedang", "Rendah"],
        index=1,
        key="new_priority",
        label_visibility="collapsed",
    )
st.button("➕ Tambah tugas", on_click=add_task, use_container_width=True)

st.divider()

# Statistik & progres
total = len(st.session_state.tasks)
selesai = sum(t["done"] for t in st.session_state.tasks)
if total:
    st.progress(selesai / total, text=f"{selesai} dari {total} tugas selesai")

# Filter
filter_opsi = st.radio(
    "Tampilkan", ["Semua", "Aktif", "Selesai"], horizontal=True
)

tasks = st.session_state.tasks
if filter_opsi == "Aktif":
    tasks = [t for t in tasks if not t["done"]]
elif filter_opsi == "Selesai":
    tasks = [t for t in tasks if t["done"]]

# Daftar tugas
ikon = {"Tinggi": "🔴", "Sedang": "🟡", "Rendah": "🟢"}

if not tasks:
    st.info("Belum ada tugas untuk ditampilkan.")
else:
    for t in tasks:
        c1, c2 = st.columns([6, 1])
        with c1:
            label = f"{ikon[t['priority']]} {t['text']}"
            if t["done"]:
                label = f"~~{label}~~"
            st.checkbox(
                label,
                value=t["done"],
                key=f"chk_{t['id']}",
                on_change=toggle_task,
                args=(t["id"],),
            )
        with c2:
            st.button(
                "🗑️",
                key=f"del_{t['id']}",
                on_click=delete_task,
                args=(t["id"],),
                help="Hapus tugas",
            )

if selesai:
    st.button("Hapus semua yang selesai", on_click=clear_done)
