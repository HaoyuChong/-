import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from mpl_toolkits.mplot3d import Axes3D
import math

class TriangleCalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("空间三角形计算器（含3D绘图）")
        self.root.geometry("900x700")
        self.root.resizable(True, True)

        self.fig = None
        self.canvas = None

        self.create_widgets()

    def create_widgets(self):
        # 标题
        title = tk.Label(self.root, text="空间三角形属性计算器", font=("Arial", 16, "bold"))
        title.pack(pady=10)

        # 输入框架
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)

        tk.Label(input_frame, text="请输入三个点的坐标 (P, Q, R):", font=("Arial", 10)).grid(row=0, column=0, columnspan=6, pady=5)

        # 点 P
        tk.Label(input_frame, text="P:").grid(row=1, column=0, padx=5)
        self.px = tk.Entry(input_frame, width=8)
        self.py = tk.Entry(input_frame, width=8)
        self.pz = tk.Entry(input_frame, width=8)
        self.px.grid(row=1, column=1)
        self.py.grid(row=1, column=2)
        self.pz.grid(row=1, column=3)
        tk.Label(input_frame, text="(x, y, z)").grid(row=1, column=4)

        # 点 Q
        tk.Label(input_frame, text="Q:").grid(row=2, column=0, padx=5)
        self.qx = tk.Entry(input_frame, width=8)
        self.qy = tk.Entry(input_frame, width=8)
        self.qz = tk.Entry(input_frame, width=8)
        self.qx.grid(row=2, column=1)
        self.qy.grid(row=2, column=2)
        self.qz.grid(row=2, column=3)
        tk.Label(input_frame, text="(x, y, z)").grid(row=2, column=4)

        # 点 R
        tk.Label(input_frame, text="R:").grid(row=3, column=0, padx=5)
        self.rx = tk.Entry(input_frame, width=8)
        self.ry = tk.Entry(input_frame, width=8)
        self.rz = tk.Entry(input_frame, width=8)
        self.rx.grid(row=3, column=1)
        self.ry.grid(row=3, column=2)
        self.rz.grid(row=3, column=3)
        tk.Label(input_frame, text="(x, y, z)").grid(row=3, column=4)

        # 默认值
        self.px.insert(0, "4"); self.py.insert(0, "4"); self.pz.insert(0, "3")
        self.qx.insert(0, "-1"); self.qy.insert(0, "-2"); self.qz.insert(0, "-5")
        self.rx.insert(0, "5"); self.ry.insert(0, "-4"); self.rz.insert(0, "-4")

        # 按钮框架
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        calc_btn = tk.Button(btn_frame, text="计算并绘图", command=self.calculate, bg="#4CAF50", fg="white", font=("Arial", 12))
        calc_btn.grid(row=0, column=0, padx=10)

        clear_btn = tk.Button(btn_frame, text="清空结果", command=self.clear_all, font=("Arial", 10))
        clear_btn.grid(row=0, column=1, padx=10)

        # 结果与图形分栏
        paned_window = tk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        paned_window.pack(fill="both", expand=True, padx=10, pady=5)

        # 左侧：文本结果
        result_frame = tk.Frame(paned_window)
        paned_window.add(result_frame, width=400)

        tk.Label(result_frame, text="计算结果:", font=("Arial", 10, "bold")).pack(anchor="w", padx=5)
        self.result_text = tk.Text(result_frame, height=20, width=50, font=("Courier", 10))
        self.result_text.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        scrollbar = tk.Scrollbar(result_frame, orient="vertical", command=self.result_text.yview)
        scrollbar.pack(side="right", fill="y")
        self.result_text.config(yscrollcommand=scrollbar.set)

        # 右侧：3D绘图区域
        plot_frame = tk.Frame(paned_window)
        paned_window.add(plot_frame)

        tk.Label(plot_frame, text="3D 视图", font=("Arial", 10, "bold")).pack(anchor="w", padx=5)
        self.plot_canvas_frame = tk.Frame(plot_frame)
        self.plot_canvas_frame.pack(fill="both", expand=True, padx=5, pady=5)

    def get_point(self, x_entry, y_entry, z_entry):
        try:
            x = float(x_entry.get())
            y = float(y_entry.get())
            z = float(z_entry.get())
            return (x, y, z)
        except ValueError:
            raise ValueError("请输入有效的数字")

    def vector(self, a, b):
        return (b[0] - a[0], b[1] - a[1], b[2] - a[2])

    def distance(self, a, b):
        return math.sqrt(sum((a[i] - b[i])**2 for i in range(3)))

    def dot(self, u, v):
        return sum(u[i] * v[i] for i in range(3))

    def cross(self, u, v):
        return (
            u[1]*v[2] - u[2]*v[1],
            u[2]*v[0] - u[0]*v[2],
            u[0]*v[1] - u[1]*v[0]
        )

    def calculate(self):
        try:
            # 获取输入
            p = self.get_point(self.px, self.py, self.pz)
            q = self.get_point(self.qx, self.qy, self.qz)
            r = self.get_point(self.rx, self.ry, self.rz)

            # 计算向量
            pq = self.vector(p, q)
            pr = self.vector(p, r)
            qr = self.vector(q, r)

            # 边长
            len_pq = self.distance(p, q)
            len_qr = self.distance(q, r)
            len_rp = self.distance(r, p)

            # 角度
            cos_p = self.dot(pq, pr) / (len_pq * len_rp)
            angle_p = math.degrees(math.acos(max(-1, min(1, cos_p))))

            qp = self.vector(q, p)
            cos_q = self.dot(qp, qr) / (len_pq * len_qr)
            angle_q = math.degrees(math.acos(max(-1, min(1, cos_q))))

            rq = self.vector(r, q)
            rp = self.vector(r, p)
            cos_r = self.dot(rp, rq) / (len_rp * len_qr)
            angle_r = math.degrees(math.acos(max(-1, min(1, cos_r))))

            # 周长和面积
            perimeter = len_pq + len_qr + len_rp
            cross_pq_pr = self.cross(pq, pr)
            area = 0.5 * math.sqrt(sum(comp**2 for comp in cross_pq_pr))

            # 平面方程
            a, b, c = cross_pq_pr
            d_val = a * p[0] + b * p[1] + c * p[2]
            if a < 0 or (a == 0 and b < 0) or (a == b == 0 and c < 0):
                a, b, c, d_val = -a, -b, -c, -d_val

            # 清空旧结果
            self.result_text.delete(1.0, tk.END)
            self.result_text.insert(tk.END, "📊 三角形属性计算结果\n")
            self.result_text.insert(tk.END, "="*50 + "\n")
            self.result_text.insert(tk.END, f"点 P: ({p[0]}, {p[1]}, {p[2]})\n")
            self.result_text.insert(tk.END, f"点 Q: ({q[0]}, {q[1]}, {q[2]})\n")
            self.result_text.insert(tk.END, f"点 R: ({r[0]}, {r[1]}, {r[2]})\n\n")

            self.result_text.insert(tk.END, "📏 边长:\n")
            self.result_text.insert(tk.END, f"  PQ = {len_pq:.4f}\n")
            self.result_text.insert(tk.END, f"  QR = {len_qr:.4f}\n")
            self.result_text.insert(tk.END, f"  RP = {len_rp:.4f}\n\n")

            self.result_text.insert(tk.END, "📐 角度（度）:\n")
            self.result_text.insert(tk.END, f"  在 P: {angle_p:.2f}°\n")
            self.result_text.insert(tk.END, f"  在 Q: {angle_q:.2f}°\n")
            self.result_text.insert(tk.END, f"  在 R: {angle_r:.2f}°\n")
            self.result_text.insert(tk.END, f"  总和: {angle_p + angle_q + angle_r:.2f}°\n\n")

            self.result_text.insert(tk.END, f"🔁 周长: {perimeter:.4f}\n")
            self.result_text.insert(tk.END, f"📐 面积: {area:.4f}\n\n")

            self.result_text.insert(tk.END, "🪐 平面方程:\n")
            self.result_text.insert(tk.END, f"  {a}x + {b}y + {c}z = {d_val:.0f}\n")

            # 绘图
            self.plot_triangle(p, q, r, (a,b,c))

        except Exception as e:
            messagebox.showerror("输入错误", f"输入无效或计算出错：\n{str(e)}")

    def plot_triangle(self, p, q, r, normal_vec):
        # 清除旧图
        for widget in self.plot_canvas_frame.winfo_children():
            widget.destroy()

        # 创建新图形
        fig = plt.Figure(figsize=(6, 5), dpi=100)
        ax = fig.add_subplot(111, projection='3d')

        # 所有点
        points = [p, q, r]
        xs, ys, zs = zip(*points)

        # 绘制三角形
        triangle = [p, q, r, p]  # 闭合
        tx, ty, tz = zip(*triangle)
        ax.plot(tx, ty, tz, 'b-', label="三角形边", linewidth=2)
        ax.scatter(xs, ys, zs, color='red', s=100, label="顶点", edgecolors='black')

        # 标注点
        for i, pt in enumerate([p, q, r]):
            ax.text(pt[0], pt[1], pt[2], f"  PQR"[i], fontsize=12, ha='left')

        # 绘制法向量（从重心出发）
        center = [(p[0]+q[0]+r[0])/3, (p[1]+q[1]+r[1])/3, (p[2]+q[2]+r[2])/3]
        norm_length = max(len(pq := self.vector(p,q)), len(pr := self.vector(p,r))) * 0.8
        n_mag = math.sqrt(normal_vec[0]**2 + normal_vec[1]**2 + normal_vec[2]**2)
        if n_mag > 0:
            dir_vec = [normal_vec[i] / n_mag * norm_length for i in range(3)]
            ax.quiver(center[0], center[1], center[2],
                      dir_vec[0], dir_vec[1], dir_vec[2],
                      color='green', arrow_length_ratio=0.1, label='法向量')

        # 设置范围
        all_coords = xs + ys + zs
        padding = max((max(all_coords) - min(all_coords)) * 0.1, 2)
        ax.set_xlim(min(xs)-padding, max(xs)+padding)
        ax.set_ylim(min(ys)-padding, max(ys)+padding)
        ax.set_zlim(min(zs)-padding, max(zs)+padding)

        # 标签和标题
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")
        ax.set_title("空间三角形 3D 视图", fontsize=14)
        ax.legend()

        # 嵌入到 Tkinter
        canvas = FigureCanvasTkAgg(fig, self.plot_canvas_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

        self.fig = fig
        self.canvas = canvas

    def clear_all(self):
        self.result_text.delete(1.0, tk.END)
        for widget in self.plot_canvas_frame.winfo_children():
            widget.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = TriangleCalculatorApp(root)
    root.mainloop()