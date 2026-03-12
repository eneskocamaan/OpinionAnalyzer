import customtkinter as ctk
from PIL import Image
import time
import SocialMedia, ai
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading

 

class Main:
    def __init__(self, master):
        self.frame = ctk.CTkFrame(master)
        self.frame.pack(fill='both', expand=True)
        
        self.widgets_to_destroy = []

        self.Home_image = ctk.CTkImage(Image.open("logo.png"),size=(30, 30))
        self.Twitter_image = ctk.CTkImage(Image.open("twitter.png"),size=(20, 20))
        self.Youtube_image = ctk.CTkImage(Image.open("youtube.png"),size=(20, 20))
        self.Instagram_image = ctk.CTkImage(Image.open("instagram.png"),size=(20, 20))
        self.Twitch_image = ctk.CTkImage(Image.open("twitch.png"),size=(20, 20))
        self.Kick_image = ctk.CTkImage(Image.open("kick.png"),size=(20, 20))

        
        self.navigation_frame = ctk.CTkFrame(self.frame, corner_radius=0)
        self.navigation_frame.place(relx=0.12)

        self.navigation_frame_label = ctk.CTkLabel(self.navigation_frame,text="")
        self.navigation_frame_label.grid(row=0, column=0, padx=25, pady=15)

        self.home_button = ctk.CTkButton(self.navigation_frame, corner_radius=10, width=10,height=10, border_spacing=10, text="", 
                                                   fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"),
                                                   image=self.Home_image,command=self.home_page)
        self.home_button.grid(row=0, column=0,sticky="w")

        self.twitter_button = ctk.CTkButton(self.navigation_frame, corner_radius=10, height=40, border_spacing=10, text="Twitter(X)", 
                                                   fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"),
                                                   image=self.Twitter_image,command=self.twitter_page)
        self.twitter_button.grid(row=0, column=1,sticky="ew")

        self.youtube_button = ctk.CTkButton(self.navigation_frame, corner_radius=10, height=40, border_spacing=10, text="Youtube", 
                                                   fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"),
                                                   image=self.Youtube_image,command=self.youtube_page)
        self.youtube_button.grid(row=0, column=2,sticky="ew")

        self.instagram_button = ctk.CTkButton(self.navigation_frame, corner_radius=10, height=40, border_spacing=10, text="Instagram", 
                                                   fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"),
                                                   image=self.Instagram_image,command=self.instagram_page)
        self.instagram_button.grid(row=0, column=3,sticky="ew")

        self.twitch_button = ctk.CTkButton(self.navigation_frame, corner_radius=10, height=40, border_spacing=10, text="Twitch", 
                                                   fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"),
                                                   image=self.Twitch_image,command=self.twitch_page)
        self.twitch_button.grid(row=0, column=4,sticky="ew")

        self.kick_button = ctk.CTkButton(self.navigation_frame, corner_radius=10, height=40, border_spacing=10, text="Kick", 
                                                   fg_color="transparent", text_color=("gray10", "gray90"), hover_color=("gray70", "gray30"),
                                                   image=self.Kick_image,command=self.kick_page)
        self.kick_button.grid(row=0, column=5,sticky="ew")


    def home_page(self):
        for widget in self.widgets_to_destroy:
            widget.destroy()
        self.widgets_to_destroy = []

        self.welcome_label = ctk.CTkLabel(self.frame,width=300,height=100, text="OPINION ANALYZER",text_color="#b2a5e9",font=ctk.CTkFont(family="Helvatica",size=30))
        self.welcome_label.place(relx=0.35, y=60)
        self.widgets_to_destroy.append(self.welcome_label)
        

    def twitter_page(self):
        for widget in self.widgets_to_destroy:
            widget.destroy()
        self.widgets_to_destroy = []
        self.sm="twitter"
        self.twitter_label = ctk.CTkLabel(self.frame,width=300,height=100, text="Twitter",text_color="#1d9bf0",
                                          font=ctk.CTkFont(family="Helvatica",size=40))
        self.twitter_label.place(x=20, y=60)
        self.widgets_to_destroy.append(self.twitter_label)

        self.twitter_entry = ctk.CTkEntry(self.frame,width=300,height=30,border_color="#1d9bf0" ,placeholder_text="Link giriniz...")
        self.twitter_entry.place(x=20,y=150)
        self.twitter_nick_entry = ctk.CTkEntry(self.frame,width=145,height=30,border_color="#207ab7" ,placeholder_text="Kullanıcı Adı...",show="*")
        self.twitter_nick_entry.place(x=20,y=185)
        self.twitter_password_entry = ctk.CTkEntry(self.frame,width=145,height=30,border_color="#207ab7" ,placeholder_text="Şifre...",show="*")
        self.twitter_password_entry.place(x=175,y=185)
        self.check_button = ctk.CTkButton(self.frame, width=170,text="Yorum Çek",fg_color="#1d9bf0",hover_color="#207ab7", 
                                          command=lambda: self.twitter_link_check(self.twitter_entry.get(),self.twitter_nick_entry.get(),self.twitter_password_entry.get()))
        self.check_button.place(x=80, y=265)
        self.fit_button = ctk.CTkButton(self.frame, width=170,text="Analizi Başlat", fg_color="#1d9bf0",hover_color="#207ab7",
                                        command=self.learn_ai)
        self.fit_button.place(x=80, y=305)
        self.graphic_button = ctk.CTkButton(self.frame, width=170,text="Grafik Oluştur", fg_color="#1d9bf0",hover_color="#207ab7",
                                            command=self.graphic)
        self.graphic_button.place(x=80, y=345)
        self.widgets_to_destroy.append(self.twitter_entry)
        self.widgets_to_destroy.append(self.check_button)
        self.widgets_to_destroy.append(self.twitter_password_entry)
        self.widgets_to_destroy.append(self.twitter_nick_entry)
        self.widgets_to_destroy.append(self.fit_button)
        self.widgets_to_destroy.append(self.graphic_button)


        self.column_label = ctk.CTkLabel(self.frame,width=5,height=500,text="",bg_color="#414141")
        self.column_label.place(x=350, y=330, anchor='center')
        self.widgets_to_destroy.append(self.column_label)

    def twitter_link_check(self,link,nick,password):
        if not link.startswith("https://twitter.com/"):
            message_label = ctk.CTkLabel(self.frame, text="Hatalı Link Girdiniz Tekrar Deneyiniz!",text_color="red" ,fg_color="transparent",
                                        font=ctk.CTkFont(size=16))
            message_label.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label)
            self.frame.after(3000, message_label.destroy)
        else:
            try:
                SocialMedia.Twitter.start(link,nick,password)
                message_label2 = ctk.CTkLabel(self.frame, text="Tüm Yorumlar Başarıyla Çekildi!",text_color="green", fg_color="transparent",
                                              font=ctk.CTkFont(size=16))
                message_label2.place(x=160, y=570, anchor='center')
                self.widgets_to_destroy.append(message_label2)
                self.frame.after(3000, message_label2.destroy)
            except Exception:
                message_label = ctk.CTkLabel(self.frame, text="Kullanıcı Adı veya Şifre Hatalı!",text_color="red" ,fg_color="transparent",
                                             font=ctk.CTkFont(size=16))
                message_label.place(x=160, y=570, anchor='center')
                self.widgets_to_destroy.append(message_label)
                self.frame.after(3000, message_label.destroy)


    def youtube_page(self):
        for widget in self.widgets_to_destroy:
            widget.destroy()
        self.widgets_to_destroy = []
        self.sm="youtube"
        self.youtube_label = ctk.CTkLabel(self.frame,width=300,height=100, text="Youtube",text_color="#fe0100",
                                          font=ctk.CTkFont(family="Helvatica",size=40))
        self.youtube_label.place(x=20, y=60)
        self.widgets_to_destroy.append(self.youtube_label)

        self.youtube_entry = ctk.CTkEntry(self.frame,width=300,height=30,border_color="#fe0100" ,placeholder_text="Link giriniz...")
        self.youtube_entry.place(x=20,y=150)
        self.check_button = ctk.CTkButton(self.frame, width=170,text="Yorum Çek", fg_color="#fe0100",hover_color="#b81414",
                                          command=lambda: self.youtube_link_check(self.youtube_entry.get()))
        self.check_button.place(x=80, y=230)
        self.fit_button = ctk.CTkButton(self.frame, width=170,text="Analizi Başlat", fg_color="#fe0100",hover_color="#b81414",
                                        command=self.learn_ai)
        self.fit_button.place(x=80, y=270)
        self.graphic_button = ctk.CTkButton(self.frame, width=170,text="Grafik Oluştur", fg_color="#fe0100",hover_color="#b81414",
                                            command=self.graphic)
        self.graphic_button.place(x=80, y=310)
        self.widgets_to_destroy.append(self.youtube_entry)
        self.widgets_to_destroy.append(self.check_button)
        self.widgets_to_destroy.append(self.graphic_button)
        self.widgets_to_destroy.append(self.fit_button)

        self.column_label = ctk.CTkLabel(self.frame,width=5,height=500,text="",bg_color="#414141")
        self.column_label.place(x=350, y=330, anchor='center')
        self.widgets_to_destroy.append(self.column_label)

    def youtube_link_check(self,link):
        if not link.startswith("https://www.youtube.com/"):
            message_label = ctk.CTkLabel(self.frame, text="Hatalı Link Girdiniz Tekrar Deneyiniz!",text_color="red" ,fg_color="transparent",
                                         font=ctk.CTkFont(size=16))
            message_label.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label)
            self.frame.after(3000, message_label.destroy)
        else:
            SocialMedia.Youtube.start(link)
            message_label = ctk.CTkLabel(self.frame, text="Tüm Yorumlar Başarıyla Çekildi!", text_color="green", fg_color="transparent",
                                        font=ctk.CTkFont(size=16))
            message_label.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label)
            self.frame.after(3000, message_label.destroy)
        

    def instagram_page(self):
        for widget in self.widgets_to_destroy:
            widget.destroy()
        self.widgets_to_destroy = []
        self.sm="instagram"
        self.instagram_label = ctk.CTkLabel(self.frame,width=300,height=100, text="Instagram",text_color="#fc01bc",
                                          font=ctk.CTkFont(family="Helvatica",size=40))
        self.instagram_label.place(x=20, y=60)
        self.widgets_to_destroy.append(self.instagram_label)

        self.instagram_entry = ctk.CTkEntry(self.frame,width=300,height=30,border_color="#fc01bc" ,placeholder_text="Link giriniz...")
        self.instagram_entry.place(x=20,y=150)
        self.instagram_nick_entry = ctk.CTkEntry(self.frame,width=145,height=30,border_color="#fc01bc" ,placeholder_text="Kullanıcı Adı...",show="*")
        self.instagram_nick_entry.place(x=20,y=185)
        self.instagram_password_entry = ctk.CTkEntry(self.frame,width=145,height=30,border_color="#fc01bc" ,placeholder_text="Şifre...",show="*")
        self.instagram_password_entry.place(x=175,y=185)
        self.check_button = ctk.CTkButton(self.frame, width=170,text="Yorum Çek",fg_color="#fc01bc",hover_color="#b6158d", command=lambda: self.twitter_link_check(self.instagram_entry.get(),self.instagram_nick_entry.get(),self.instagram_password_entry.get()))
        self.check_button.place(x=80, y=265)
        self.fit_button = ctk.CTkButton(self.frame, width=170,text="Model Eğitimini Başlat", fg_color="#fc01bc",hover_color="#b6158d",command=self.learn_ai)
        self.fit_button.place(x=80, y=305)
        self.graphic_button = ctk.CTkButton(self.frame, width=170,text="Grafik Oluştur", fg_color="#fc01bc",hover_color="#b6158d",
                                            command=self.graphic)
        self.graphic_button.place(x=80, y=345)
        self.widgets_to_destroy.append(self.instagram_entry)
        self.widgets_to_destroy.append(self.check_button)
        self.widgets_to_destroy.append(self.instagram_password_entry)
        self.widgets_to_destroy.append(self.instagram_nick_entry)
        self.widgets_to_destroy.append(self.fit_button)
        self.widgets_to_destroy.append(self.graphic_button)


        self.column_label = ctk.CTkLabel(self.frame,width=5,height=500,text="",bg_color="#414141")
        self.column_label.place(x=350, y=330, anchor='center')
        self.widgets_to_destroy.append(self.column_label)

    def instagram_link_check(self,link,nick,password):
        if not link.startswith("https://www.instagram.com/"):
            message_label = ctk.CTkLabel(self.frame, text="Hatalı Link Girdiniz Tekrar Deneyiniz!",text_color="red" ,fg_color="transparent")
            message_label.place(relx=0.44, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label)
            self.frame.after(3000, message_label.destroy)
        else:
            try:
                SocialMedia.Instagram.start(link,nick,password)
                message_label2 = ctk.CTkLabel(self.frame, text="Tüm Yorumlar Çekildi!", fg_color="transparent")
                message_label2.place(relx=0.4, y=570, anchor='center')
                self.widgets_to_destroy.append(message_label2)
                self.frame.after(3000, message_label2.destroy)
            except Exception:
                message_label = ctk.CTkLabel(self.frame, text="Kullanıcı Adı veya Şifre Hatalı!",text_color="red" ,fg_color="transparent")
                message_label.place(relx=0.43, y=570, anchor='center')
                self.widgets_to_destroy.append(message_label)
                self.frame.after(3000, message_label.destroy)



    def twitch_page(self):
        for widget in self.widgets_to_destroy:
            widget.destroy()
        self.widgets_to_destroy = []
        self.sm="twitch"
        self.twitch_label = ctk.CTkLabel(self.frame,width=300,height=100, text="Twitch",text_color="#9244ff",
                                          font=ctk.CTkFont(family="Helvatica",size=40))
        self.twitch_label.place(x=20, y=60)
        self.widgets_to_destroy.append(self.twitch_label)

        self.twitch_entry = ctk.CTkEntry(self.frame,width=300,height=30,border_color="#9244ff" ,placeholder_text="Link giriniz...")
        self.twitch_entry.place(x=20,y=150)
        self.check_button = ctk.CTkButton(self.frame, width=170,text="Yorum Çek", fg_color="#9244ff",hover_color="#6b2cbc",command=lambda: self.twitch_link_check(self.twitch_entry.get()))
        self.check_button.place(x=80, y=230)
        self.emotion_button = ctk.CTkButton(self.frame, width=170,text="Analizi Başlat", fg_color="#9244FF",hover_color="#6b2cbc",command=self.learn_ai)
        self.emotion_button.place(x=80, y=270)
        self.graphic_button = ctk.CTkButton(self.frame, width=170,text="Grafik Oluştur", fg_color="#9244FF",hover_color="#6b2cbc",
                                            command=self.graphic)
        self.graphic_button.place(x=80, y=310)
        self.widgets_to_destroy.append(self.twitch_entry)
        self.widgets_to_destroy.append(self.check_button)
        self.widgets_to_destroy.append(self.emotion_button)
        self.widgets_to_destroy.append(self.graphic_button)

        self.column_label = ctk.CTkLabel(self.frame,width=5,height=500,text="",bg_color="#414141")
        self.column_label.place(x=350, y=330, anchor='center')
        self.widgets_to_destroy.append(self.column_label)

    def twitch_link_check(self,link):
        if not link.startswith("https://www.twitch.tv/"):
            message_label = ctk.CTkLabel(self.frame, text="Hatalı Link Girdiniz Tekrar Deneyiniz!",text_color="red" ,fg_color="transparent",
                                         font=ctk.CTkFont(size=16))
            message_label.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label)
            self.frame.after(3000, message_label.destroy)
        else:
            SocialMedia.Twitch.start(link)
            message_label2 = ctk.CTkLabel(self.frame, text="Tüm Yorumlar Başarıyla Çekildi!",text_color="green", fg_color="transparent",
                                          font=ctk.CTkFont(size=16))
            message_label2.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label2)
            self.frame.after(3000, message_label2.destroy)




    def kick_page(self):
        for widget in self.widgets_to_destroy:
            widget.destroy()
        self.widgets_to_destroy = []
        self.sm="kick"
        self.kick_label = ctk.CTkLabel(self.frame,width=300,height=100, text="Kick",text_color="#53fb1a",
                                          font=ctk.CTkFont(family="Helvatica",size=40))
        self.kick_label.place(x=20, y=60)
        self.widgets_to_destroy.append(self.kick_label)

        self.kick_entry = ctk.CTkEntry(self.frame,width=300,height=30,border_color="#53fb1a" ,placeholder_text="Link giriniz...")
        self.kick_entry.place(x=20,y=150)
        self.check_button = ctk.CTkButton(self.frame, width=170,text="Yorum Çek", fg_color="#53cc23",hover_color="#5be02b",command=lambda: self.kick_link_check(self.kick_entry.get()))
        self.check_button.place(x=80, y=230)
        self.emotion_button = ctk.CTkButton(self.frame, width=170,text="Model Eğitimini Başlat", fg_color="#53cc23",hover_color="#5be02b",command=self.learn_ai)
        self.emotion_button.place(x=80, y=270)
        self.graphic_button = ctk.CTkButton(self.frame, width=170,text="Grafik Oluştur", fg_color="#53cc23",hover_color="#5be02b",
                                            command=self.graphic)
        self.graphic_button.place(x=80, y=310)
        self.widgets_to_destroy.append(self.kick_entry)
        self.widgets_to_destroy.append(self.check_button)
        self.widgets_to_destroy.append(self.emotion_button)
        self.widgets_to_destroy.append(self.graphic_button)

        self.column_label = ctk.CTkLabel(self.frame,width=5,height=500,text="",bg_color="#414141")
        self.column_label.place(x=350, y=330, anchor='center')
        self.widgets_to_destroy.append(self.column_label)

    def kick_link_check(self,link):
        if not link.startswith("https://kick.com/"):
            message_label = ctk.CTkLabel(self.frame, text="Hatalı Link Girdiniz Tekrar Deneyiniz!",text_color="red" ,fg_color="transparent",
                                         font=ctk.CTkFont(size=16))
            message_label.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label)
            self.frame.after(3000, message_label.destroy)
        else:
            SocialMedia.Kick.start(link)
            message_label2 = ctk.CTkLabel(self.frame, text="Tüm Yorumlar Başarıyla Çekildi!",text_color="green", fg_color="transparent",
                                          font=ctk.CTkFont(size=16))
            message_label2.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label2)
            self.frame.after(3000, message_label2.destroy)



    def learn_ai(self):
        import ai

        def analyze_and_update():
            try:
                ai_instance = ai.AI()

                self.truth = ai_instance.fit_ai(self.sm)

                message_label3 = ctk.CTkLabel(self.frame, text="Yorumlar Analiz Edildi!", text_color="green", fg_color="transparent",
                                            font=ctk.CTkFont(size=16))
                message_label3.place(x=160, y=570, anchor='center')
                self.frame.after(3000, message_label3.destroy)
                truth_label = ctk.CTkLabel(self.frame, text=f"Model Doğruluğu: %{self.truth} ", text_color="white", fg_color="transparent",
                                        font=ctk.CTkFont(size=18, weight="bold"))
                truth_label.place(x=470, y=100, anchor='center')

                self.widgets_to_destroy.append(truth_label)
            except FileNotFoundError:
                message_label2 = ctk.CTkLabel(self.frame, text="Yorum Dosyası Bulunmadı!", text_color="red", fg_color="transparent",
                                            font=ctk.CTkFont(size=16))
                message_label2.place(x=160, y=570, anchor='center')
                self.widgets_to_destroy.append(message_label2)
                self.frame.after(3000, message_label2.destroy)

        # Create a thread for running the analysis and updating the GUI
        analysis_thread = threading.Thread(target=analyze_and_update)
        analysis_thread.start()


    def graphic(self):
        try:
            df = pd.read_excel('results.xlsx')
            second_column = df.iloc[:, 1]
            value_counts = second_column.value_counts()

            value_label = ctk.CTkLabel(self.frame, text=((value_counts.to_string(header=False, name=False))), fg_color="transparent",
                                          font=ctk.CTkFont(size=16))
            value_label.place(x=920, y=200, anchor='center')
            self.widgets_to_destroy.append(value_label)

            plot_frame = ctk.CTkFrame(self.frame)
            plot_frame.place(x=370,y=140)
            fig, ax = plt.subplots(figsize=(6, 4))
            value_counts.plot(kind='bar',ax=ax)
            
            plt.xticks(rotation=30)
            plt.tight_layout()
            canvas = FigureCanvasTkAgg(fig, master=plot_frame)
            canvas.draw()
            canvas.get_tk_widget().pack()

            self.widgets_to_destroy.append(plot_frame)

            message_label = ctk.CTkLabel(self.frame, text="Grafik Oluşturuldu!",text_color="green", fg_color="transparent",
                                          font=ctk.CTkFont(size=16))
            message_label.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label)
            self.frame.after(3000, message_label.destroy)
        except FileNotFoundError:
            message_label2 = ctk.CTkLabel(self.frame, text="Grafik Bulunamadı!",text_color="red" ,fg_color="transparent",
                                         font=ctk.CTkFont(size=16))
            message_label2.place(x=160, y=570, anchor='center')
            self.widgets_to_destroy.append(message_label2)
            self.frame.after(3000, message_label2.destroy)
        
    

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    root = ctk.CTk()
    root.geometry("1000x600")
    root.resizable(width="FALSE", height="FALSE")
    root.title("Opinion Analyzer")
    root.iconbitmap("logo.ico")

    app = Main(root).home_page()

    root.mainloop()
