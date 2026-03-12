from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time
import json
import keyboard

class Twitter():
     def start(url,nick,password):        
        data=[]
        driver=webdriver.Chrome()
        driver.get("https://twitter.com/")

        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR, '[data-testid="loginButton"]').click()
        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR,'[autocomplete="username"]').send_keys(nick)
        time.sleep(1)
        driver.find_element(By.CSS_SELECTOR,'[role="button"][class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-ywje51 r-usiww2 r-13qz1uu r-2yi16 r-1qi8awa r-ymttw5 r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l"]').click()
        time.sleep(1)
        driver.find_element(By.CSS_SELECTOR,'[autocomplete="current-password"]').send_keys(password)
        time.sleep(1)
        driver.find_element(By.CSS_SELECTOR,'[role="button"][class="css-175oi2r r-sdzlij r-1phboty r-rs99b7 r-lrvibr r-19yznuf r-64el8z r-1dye5f7 r-1loqt21 r-o7ynqc r-6416eg r-1ny4l3l"]').click()
        time.sleep(3)

        driver.get(url)
        time.sleep(2)

        last_height = driver.execute_script("return document.documentElement.scrollHeight")
        driver.execute_script("window.scrollBy(0, 400);")
        time.sleep(2)

        while True:
            driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
            time.sleep(3)
            new_height = driver.execute_script("return document.documentElement.scrollHeight")

            soup=BeautifulSoup(driver.page_source,"html.parser")
            

            comments=soup.find_all("div",{"data-testid":"tweetText"})
            names=soup.find_all("div",{"class":"css-1rynq56 r-dnmrzs r-1udh08x r-3s2u2q r-bcqeeo r-qvutc0 r-37j5jr r-a023e6 r-rjixqe r-16dba41 r-18u37iz r-1wvb978"})


            for name, comment in zip(names, comments):
                data.append({"Name": name.text.strip(), "Comment": comment.text})

            if new_height == last_height:
                break
            last_height = new_height


        with open("twitter.json", 'w', encoding='utf-8-sig') as file:
                json.dump(data, file, ensure_ascii=False, indent=4)

class Youtube():
      def start(url):

        data = []
        driver = webdriver.Chrome()
        driver.get(url)
        time.sleep(5)
        last_height = driver.execute_script("return document.documentElement.scrollHeight")
        driver.execute_script("window.scrollBy(0, 400);")
        time.sleep(3)

        while True:
            driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")
            time.sleep(2)
            new_height = driver.execute_script("return document.documentElement.scrollHeight")

            if new_height == last_height:
                break
            last_height = new_height

        soup=BeautifulSoup(driver.page_source,"html.parser")
        comments=soup.find_all("span",{"class":"yt-core-attributed-string yt-core-attributed-string--white-space-pre-wrap"})
        names=soup.find_all("span",{"class":"style-scope ytd-comment-view-model style-scope ytd-comment-view-model"})

        for name,comment in zip(names,comments):
            data.append({"Name": name.text.strip(),"Comment":comment.text})


        with open("youtube.json", 'w', encoding='utf-8-sig') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)


        driver.close()

class Instagram():
      def start(url,nick,password):

        data=[]
        driver=webdriver.Chrome()
        driver.get("https://www.instagram.com/")

        time.sleep(3)
        driver.find_element(By.CSS_SELECTOR,'[name="username"]').send_keys(nick)
        time.sleep(1.5)
        driver.find_element(By.CSS_SELECTOR,'[name="password"]').send_keys(password)
        time.sleep(1.5)
        driver.find_element(By.CSS_SELECTOR,'[class=" _acan _acap _acas _aj1- _ap30"]').click()
        time.sleep(10)

        driver.get(url)
        time.sleep(5)

        post_box = driver.find_element(By.CSS_SELECTOR, '[class="x5yr21d xw2csxc x1odjw0f x1n2onr6"]')

        time.sleep(3)

        last_height = driver.execute_script("return arguments[0].scrollHeight;", post_box)

        while True:
            driver.execute_script('arguments[0].scrollTop = arguments[0].scrollHeight', post_box)
            time.sleep(2)
            new_height = driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", post_box)

            if new_height == last_height:
                break
            last_height = new_height


        soup=BeautifulSoup(driver.page_source,"html.parser")

        comments=soup.find_all("span", {"class":"x1lliihq x1plvlek xryxfnj x1n2onr6 x193iq5w xeuugli x1fj9vlw x13faqbe x1vvkbs x1s928wv xhkezso x1gmr53x x1cpjm7i x1fgarty x1943h6x x1i0vuye xvs91rp xo1l8bm x5n08af x10wh9bi x1wdrske x8viiok x18hxmgj"})
        names = soup.find_all("span", {"class":"_ap3a _aaco _aacw _aacx _aad7 _aade"})

        for name, comment in zip(names, comments):
                data.append({"Name": name.text.strip(), "Comment": comment.text})

        with open("instagram.json", 'w', encoding='utf-8-sig') as file:
                json.dump(data, file, ensure_ascii=False, indent=4)

class Twitch():
    def start(url):
        unique_names = set()
        unique_comments = set()
        data =[]

        driver = webdriver.Chrome()
        driver.get(url)

        time.sleep(10)

        while True:
            soup = BeautifulSoup(driver.page_source, "html.parser")
            
            names= soup.find_all("span", {"class": "chat-author__display-name"})
            comments= soup.find_all("span", {"data-a-target": "chat-message-text"})
            
            for name,comment in zip(names,comments):
                name = name.text.strip()
                comment = comment.text

                if comment not in unique_comments:
                    unique_names.add(name)
                    unique_comments.add(comment)

                    data.append({"Name": name, "Comment": comment})

            if keyboard.is_pressed('alt+q'):
                with open("twitch.json", 'w', encoding='utf-8-sig') as file:
                    json.dump(data, file, ensure_ascii=False, indent=4)
                    driver.quit()

class Kick():
    def start(url):
        unique_names = set()
        unique_comments = set()
        data =[]

        driver = webdriver.Chrome()
        driver.get(url)

        time.sleep(10)

        while True:
            soup = BeautifulSoup(driver.page_source, "html.parser")
            
            names= soup.find_all("span", {"class": "chat-entry-username"})
            comments= soup.find_all("span", {"class": "chat-entry-content"})
            
            for name,comment in zip(names,comments):
                name = name.text.strip()
                comment = comment.text

                if comment not in unique_comments:
                    unique_names.add(name)
                    unique_comments.add(comment)

                    data.append({"Name": name, "Comment": comment})

            if keyboard.is_pressed('alt+q'):
                with open("kick", 'w', encoding='utf-8-sig') as file:
                    json.dump(data, file, ensure_ascii=False, indent=4)
                    driver.quit()

