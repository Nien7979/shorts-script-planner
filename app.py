"""Ứng dụng desktop (Windows/macOS) — GUI tkinter, dùng lõi src.planner."""
import tkinter as tk
from src.planner import plan_script
def main():
    root=tk.Tk(); root.title("Shorts Script Planner"); root.geometry("560x680")
    tk.Label(root,text="Hook 0–2 giây",anchor="w").pack(fill="x",padx=16,pady=(12,0))
    hook=tk.Entry(root); hook.insert(0,"Con muốn trả lại quà!"); hook.pack(fill="x",padx=16)
    tk.Label(root,text="Các dòng thoại (mỗi dòng một câu)",anchor="w").pack(fill="x",padx=16,pady=(12,0))
    lines=tk.Text(root,height=6); lines.insert("end","Con chỉ muốn Ba nghỉ một ngày\nCả nhà mình chơi với nhau thôi"); lines.pack(fill="x",padx=16)
    out=tk.Text(root,height=18); out.pack(fill="both",expand=True,padx=16,pady=12)
    def calc():
        ls=[x.strip() for x in lines.get("1.0","end").splitlines() if x.strip()]
        p=plan_script(hook.get().strip(),ls)
        text=(f"Hook: {p['hook']['diem']}/10 — {'; '.join(p['hook']['ly_do'])}\n"
              f"Tổng {p['tong_so_tu']} từ, ước lượng {p['thoi_luong_uoc_tinh_s']} giây"
              f" {'(trong khung 18–25s)' if p['trong_khung_18_25s'] else '(ngoài khung 18–25s)'}\n\n{p['srt']}")
        out.delete("1.0","end"); out.insert("end",text)
    tk.Button(root,text="Lập kế hoạch + SRT",command=calc,height=2).pack(fill="x",padx=16,pady=(0,16))
    calc(); root.mainloop()
if __name__=="__main__": main()
