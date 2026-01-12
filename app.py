import pandas as pd
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.common.actions.wheel_input import ScrollOrigin


driver = webdriver.Chrome()

def comeco(url):
    driver.get(url)
    driver.maximize_window()
    time.sleep(2)

def descer_tela_para_final(velocidade = 100):
    posicao = 0
    while True:
        # desce em passos de variavel velocidade
        posicao += velocidade
        driver.execute_script(f"window.scrollTo(0, {posicao});")
        time.sleep(0.2)

        # posição atual e limite
        atual = driver.execute_script("return window.pageYOffset;")
        maximo = driver.execute_script("return document.body.scrollHeight - window.innerHeight;") - 1
        if atual >= maximo:
            break
def criar_df(lojas, segmentos, shopping):
    return pd.DataFrame(data={
        'Lojas': lojas,
        'Segmento': segmentos,
        'Shopping': shopping
    })

def descer_tela(pixels = 100):
    driver.execute_script(f"window.scrollTo(0, {pixels});")
    time.sleep(0.2)



def ShoppingCidade():

    comeco('https://www.shoppingcidade.com.br/')

    CaminhoLojas = driver.find_element(By.XPATH, '/html/body/div[1]/nav/div/div[2]/ul/li[5]/a')

    CaminhoLojas.click()
    
    descer_tela_para_final()

    container = driver.find_element(By.ID, "retorno_loja_busca")
    try: 
        Lojas = [loja.text for loja in container.find_elements(By.TAG_NAME, 'h6')]

        Segmentos = [segm.text for segm in container.find_elements(By.CSS_SELECTOR , 'small.data-novidade1')]
    except:
        print("Erro ao capturar os dados")

    return criar_df(Lojas, Segmentos, 'Shopping Cidade')


def ShoppingDelrey():
    comeco('https://shoppingdelrey.com.br/lojas/')

    descer_tela_para_final()

    stores = driver.find_elements(
        By.CSS_SELECTOR,
        "div.store-page__stores--container > div.store-page__stores--item"
    )
    try:
        Lojas = [loja.get_attribute('data-nome') for loja in stores]
        Segmentos = [segm.get_attribute('data-segmento') for segm in stores]
    except:
        print("Erro ao capturar os dados")
    
    return criar_df(Lojas, Segmentos, 'Shopping Delrey')

def ShoppingItauPower():
    comeco('https://itaupowershopping.com.br/')

    pathLojas = driver.find_element(By.XPATH, "/html/body/div[4]/section[1]/div/div[1]/div/div/div/div/div[3]/header/div[1]/div[2]/div/div[2]/a")
    pathLojas.click()

    descer_tela_para_final()


    time.sleep(2)


    pathOp = driver.find_elements(By.TAG_NAME, 'article')

    lojas = [lojas.text for lojas in pathOp]

    return criar_df(lojas, ['-']*len(lojas), 'Itaú Power Shopping')

def ShoppingEstacao():
    comeco('https://shoppingestacaobh.com.br/')

    EncontrarLojas = driver.find_element(By.XPATH, '/html/body/header/div[3]/div/div/div/div/div/div/ul/li[3]/div/a')
    botaoLojas = driver.find_element(By.XPATH, '/html/body/header/div[3]/div/div/div/div/div/div/ul/li[3]/ul/div/div/li[1]/a')

    action = ActionChains(driver)

    action.move_to_element(EncontrarLojas).perform()
    time.sleep(1)

    botaoLojas.click()

    cookie = driver.find_element(By.XPATH, '/html/body/div[1]/div[2]/a')

    cookie.click()

    descer_tela_para_final()
    time.sleep(5)

    lojas = driver.find_element(By.CSS_SELECTOR, 'body > div.main > div.inner-page > div.inner-page > div.dsa-container.dsa-d-flex > section')
    nomes = lojas.find_elements(By.TAG_NAME, 'span' )[1::4]
    seg = lojas.find_elements(By.TAG_NAME, 'span' )[2::4]
    nomesLojas = [n.text for n in nomes if n.text != '']
    segmento = [n.text for n in seg if n.text != '']

    return criar_df(nomesLojas, segmento, 'Shopping Estação')


def BHShopping(): 

    comeco("https://www.bhshopping.com.br/")

    lojas_link = driver.find_element(By.LINK_TEXT, "Lojas")
    lojas_link.click()

    cookies = driver.find_element(By.CSS_SELECTOR, '#app > div > div > div.advanced-cookie > div.btn-wrapper > button')
    cookies.click()

    while True:
        try:
            botaoCarregar = driver.find_element(By.XPATH, '/html/body/div[2]/div[3]/button')
            time.sleep(2)
            ActionChains(driver).move_to_element(botaoCarregar).click(botaoCarregar).perform()
        except:
            break



    Cards = driver.find_element(By.CLASS_NAME, 'cards')

    Nomes = [nome.text for nome in Cards.find_elements(By.TAG_NAME, 'h3') if nome.text != '']
    Segmentos = [segmento.text for segmento in Cards.find_elements(By.CLASS_NAME, 'card-category')]

    BHShopping = pd.DataFrame({'Lojas': Nomes, 'Segmento': Segmentos, 'Shopping': 'BH Shopping'})
    
    gastronomia_link = driver.find_element(By.XPATH, "/html/body/header/div/div[3]/div/nav/ul/li[3]/a")
    gastronomia_link.click()
    while True:
        try:
            botaoCarregar = driver.find_element(By.XPATH, '/html/body/div[2]/div[3]/button')
            time.sleep(2)
            ActionChains(driver).move_to_element(botaoCarregar).click(botaoCarregar).perform()
        except:
            break
    
    cards_gastro = driver.find_element(By.CLASS_NAME, 'cards')
    nomes_gastro = [nome.text for nome in cards_gastro.find_elements(By.TAG_NAME, 'h3') if nome.text != '']
    segmentos_gastro = [segmento.text for segmento in cards_gastro.find_elements(By.CLASS_NAME, 'card-category')]
    BHShopping_gastro = pd.DataFrame({'Lojas': nomes_gastro, 'Segmento': segmentos_gastro, 'Shopping': 'BH Shopping'})
    entretenimentos = ['Cinemark', 'Hot Zone', 'ParCão', 'Planeta Imaginário', 'VilAventura', 'Wow Park']
    df_entreten = pd.DataFrame(
        [{'Lojas': loja, 'Segmento': 'Entretenimento', 'Shopping': 'BH Shopping'} for loja in entretenimentos]
    )
    
    BHShopping = pd.concat([BHShopping, BHShopping_gastro,df_entreten], ignore_index=True)
    return BHShopping

def PartageBetim():
    comeco("https://www.partagebetim.com.br/")

    lojas_cookies = driver.find_element(By.XPATH, '/html/body/div[4]/div[2]/button[1]')
    lojas_cookies.click()
    
    lojasBotao = driver.find_element(By.XPATH, '/html/body/header/div/div[1]/div/ul[1]/li[1]/a')
    lojasBotao.click()

    time.sleep(2)

    listaLojas = driver.find_element(By.CLASS_NAME, 'lojas_lista')
    lojas_items = listaLojas.find_elements(By.TAG_NAME, 'li')
    
    try:
        lojas = [lojas.get_attribute('data-nome') for lojas in lojas_items]

    except:
        print("Erro ao capturar os dados")

    return criar_df(lojas, ['-']*len(lojas), 'Partage Betim')

def BigShopping():
    comeco("https://bigshopping.com.br/lojas")

    lojas_div = driver.find_element(By.ID, 'lojas')
    nomes_loja = lojas_div.find_elements(By.CSS_SELECTOR, 'div.jet-listing-dynamic-field__content')
    nome_loja = [nome.text for nome in nomes_loja if not nome.text.startswith('(') and nome.text != '']
    nome_loja.append('Cinema')
        
    time.sleep(1.5)
    
    

    return pd.DataFrame({'Lojas': nome_loja, 'Segmento': '-', 'Shopping': 'Big Shopping'})

def MinasShopping():
    comeco("https://www.minasshopping.com.br/lojas")
    
    cookies_botao = driver.find_element(By.CLASS_NAME, 'aceptCookie')
    cookies_botao.click()
    
    lista_lojas = driver.find_element(By.ID, 'lojasList')
    card_lojas = lista_lojas.find_elements(By.TAG_NAME, 'li')
    nome_loja = []
    segmento_loja = []
    for card in card_lojas:
        nome_loja.append(card.find_element(By.TAG_NAME, 'h4').text)
        if card.find_element(By.TAG_NAME, 'span').is_displayed():
            segmento_loja.append(card.find_element(By.TAG_NAME, 'span').text)
        else:
            segmento_loja.append('-')
        time.sleep(0.2)
        
    nome_loja.append('Cinema')
    segmento_loja.append('Entretenimento')
            
        
    driver.get("https://www.minasshopping.com.br/gastronomia")
    lista_lojas_gast = driver.find_element(By.ID, 'lojasList')
    card_lojas_gast = lista_lojas_gast.find_elements(By.TAG_NAME, 'li')
    nome_loja_gast = []
    segmento_loja_gast = []
    for card in card_lojas_gast:
        nome_loja_gast.append(card.find_element(By.TAG_NAME, 'h4').text)
        if card.find_element(By.TAG_NAME, 'span').is_displayed():
            segmento_loja_gast.append(card.find_element(By.TAG_NAME, 'span').text)
        else:
            segmento_loja_gast.append('-')
        
        time.sleep(0.2)
    
        
    time.sleep(1.5)
    
    lojas = pd.DataFrame({'Lojas': nome_loja, 'Segmento': segmento_loja, 'Shopping': 'Minas Shopping'})
    gastronomia = pd.DataFrame({'Lojas': nome_loja_gast, 'Segmento': segmento_loja_gast, 'Shopping': 'Minas Shopping'})
    MinasShopping = pd.concat([lojas, gastronomia], ignore_index=True)
    
    
    return MinasShopping


def ShoppingContagem():
    comeco("https://shoppingcontagem.com.br/lojas/")
    
    lista_lojas = driver.find_element(By.ID, 'lista_lojas')
    nome_lojas = [loja.text for loja in lista_lojas.find_elements(By.CLASS_NAME, 'loja-conj-nome-loja') if loja.text != '']
    nome_lojas.append('Cinema')
        
    time.sleep(1.5)

    return criar_df(nome_lojas, ['-']*len(nome_lojas), 'Shopping Contagem')

def CenterMinas():
    comeco("https://centerminas.com/lojas/")
    div_card_lojas = driver.find_elements(By.CSS_SELECTOR, 'h2.premium-blog-entry-title > a')
    nome_lojas = [loja.text for loja in div_card_lojas]
    return criar_df(nome_lojas, ['-']*len(nome_lojas), 'Center Minas')

def instanciar_shopping(lista:list):
    shoppings = {
        "delrey": ShoppingDelrey,
        "cidade": ShoppingCidade,
        "itaupower": ShoppingItauPower,
        "estacao": ShoppingEstacao,
        "bh": BHShopping,
        "partage": PartageBetim,
        "big": BigShopping,
        "minas": MinasShopping,
        "contagem": ShoppingContagem,
        "centerminas": CenterMinas
        }
    dataframes = {shopping: shoppings[shopping]() for shopping in lista}

    return pd.concat(dataframes.values(), ignore_index=True)


if __name__ == "__main__":
    lista_shoppings = [
        "delrey",
        "cidade",
        "itaupower",
        "estacao",
        "bh",
        "big",
        "contagem",
        "centerminas"
    ]

    df_shoppings = instanciar_shopping(lista_shoppings)
    print(df_shoppings)
    df_shoppings.to_excel('shoppings_mg.xlsx', index=False)
    df_shoppings.to_csv('shoppings_mg.csv', index=False)
    driver.quit()