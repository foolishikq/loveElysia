import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
from urllib.parse import quote

class VIPVideoPlayer:
    def __init__(self):
        # 创建主窗口 - 确保这里是 root 或者 window
        self.root = tk.Tk()
        self.root.title("VIP视频解析播放器")
        self.root.geometry("700x500")
        
        # 解析接口
        self.apis = [
            "https://api.yueliangjx.com/video.php?url=",
            "https://jx.m3u8.tv/jiexi/?url=",
            "https://api.m3u8.tv:2333/jiexi/?url=",
        ]
        
        # 先设置界面
        self.setup_ui()
        
    def setup_ui(self):
        """设置界面"""
        # 顶部标题
        title_label = tk.Label(
            self.root,
            text="🎬 VIP视频解析播放器",
            font=('Microsoft YaHei', 20, 'bold'),
            fg='#667eea'
        )
        title_label.pack(pady=20)
        
        # URL输入框
        url_frame = tk.Frame(self.root)
        url_frame.pack(pady=10, padx=30, fill='x')
        
        tk.Label(
            url_frame, 
            text="视频链接：",
            font=('Microsoft YaHei', 11)
        ).pack(anchor='w', pady=(0, 5))
        
        self.url_entry = tk.Entry(
            url_frame,
            font=('Microsoft YaHei', 10),
            relief='solid',
            borderwidth=1
        )
        self.url_entry.pack(fill='x', ipady=5)
        self.url_entry.insert(0, "https://")  # 预填提示
        
        # 接口选择
        api_frame = tk.Frame(self.root)
        api_frame.pack(pady=10, padx=30, fill='x')
        
        tk.Label(
            api_frame,
            text="解析接口：",
            font=('Microsoft YaHei', 11)
        ).pack(anchor='w', pady=(0, 5))
        
        self.api_var = tk.StringVar(value="接口1")
        api_combo = ttk.Combobox(
            api_frame,
            textvariable=self.api_var,
            values=["接口1", "接口2", "接口3"],
            state='readonly',
            font=('Microsoft YaHei', 10),
            width=30
        )
        api_combo.pack(fill='x')
        api_combo.current(0)
        
        # 按钮区域
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=20)
        
        # 播放按钮
        play_btn = tk.Button(
            btn_frame,
            text="▶  解析播放",
            command=self.play_video,
            font=('Microsoft YaHei', 12, 'bold'),
            bg='#667eea',
            fg='white',
            padx=30,
            pady=10,
            relief='flat',
            cursor='hand2'
        )
        play_btn.pack(side='left', padx=5)
        
        # 清空按钮
        clear_btn = tk.Button(
            btn_frame,
            text="清空",
            command=self.clear_url,
            font=('Microsoft YaHei', 11),
            padx=20,
            pady=10,
            relief='flat',
            cursor='hand2'
        )
        clear_btn.pack(side='left', padx=5)
        
        # 鼠标悬停效果
        def on_enter(e):
            e.widget.config(bg='#764ba2')
        
        def on_leave(e):
            e.widget.config(bg='#667eea')
        
        play_btn.bind('<Enter>', on_enter)
        play_btn.bind('<Leave>', on_leave)
        
        # 状态标签
        self.status_label = tk.Label(
            self.root,
            text="",
            font=('Microsoft YaHei', 10),
            fg='#666'
        )
        self.status_label.pack(pady=10)
        
        # 提示信息区域
        tips_frame = tk.LabelFrame(
            self.root,
            text="使用说明",
            font=('Microsoft YaHei', 10, 'bold'),
            fg='#667eea',
            padx=10,
            pady=10
        )
        tips_frame.pack(pady=10, padx=30, fill='both', expand=True)
        
        tips_text = """
1. 打开视频网站（腾讯视频、爱奇艺、优酷等）
2. 找到想看的VIP视频，复制浏览器地址栏的完整链接
3. 粘贴到上方输入框中
4. 选择解析接口（如失败可换其他接口）
5. 点击"解析播放"按钮

支持网站：腾讯视频 | 爱奇艺 | 优酷 | 芒果TV | B站
⚠️ 仅供学习研究使用，请支持正版视频
        """
        
        tk.Label(
            tips_frame,
            text=tips_text,
            font=('Microsoft YaHei', 9),
            fg='#666',
            justify='left',
            bg='white'
        ).pack(anchor='w')
        
    def play_video(self):
        """播放视频的核心方法"""
        url = self.url_entry.get().strip()
        
        # 验证URL
        if not url or url == "https://":
            messagebox.showwarning("提示", "请输入视频链接！")
            return
        
        if not url.startswith('http'):
            messagebox.showwarning("提示", "请输入完整的视频链接（以http开头）")
            return
        
        # 获取选中的接口
        api_name = self.api_var.get()
        if api_name == "接口1":
            api_index = 0
        elif api_name == "接口2":
            api_index = 1
        else:
            api_index = 2
        
        # 构建解析URL
        parse_url = self.apis[api_index] + quote(url)
        
        # 更新状态
        self.status_label.config(
            text=f"正在使用{api_name}解析，即将打开浏览器...",
            fg='#667eea'
        )
        self.root.update()
        
        # 在浏览器中打开
        try:
            webbrowser.open(parse_url)
            self.status_label.config(
                text=f"✅ 已在浏览器中打开播放页面！",
                fg='green'
            )
        except Exception as e:
            self.status_label.config(
                text=f"❌ 打开失败：{str(e)}",
                fg='red'
            )
            messagebox.showerror("错误", f"打开浏览器失败：{str(e)}")
    
    def clear_url(self):
        """清空输入框"""
        self.url_entry.delete(0, tk.END)
        self.url_entry.insert(0, "https://")
        self.status_label.config(text="")
    
    def run(self):
        """启动窗口"""
        self.root.mainloop()

# ============= 主程序入口 =============
if __name__ == "__main__":
    print("正在启动VIP视频解析播放器...")
    
    # 创建应用实例
    app = VIPVideoPlayer()
    
    # 运行应用（这里会显示窗口）
    print("窗口已创建，如果没看到请检查任务栏")
    app.run()
