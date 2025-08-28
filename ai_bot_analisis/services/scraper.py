import feedparser

def obtener_noticias():
    """
    Función para obtener noticias de un feed RSS.
    """
    urls_rss = [
        "https://www.cronista.com/files/rss/news.xml",
        "https://www.lapoliticaonline.com/files/rss/economia.xml",
        "https://www.lanacion.com.ar/arc/outboundfeeds/rss/?outputType=xml",
        "https://es.investing.com/rss/news_1065.rss",
        "https://es.investing.com/rss/market_overview.rss",
        "https://www.clarin.com/rss/politica/",
        "https://www.clarin.com/rss/economia/"
    ]

    noticias = []
    for url in urls_rss:
        try:
            feed = feedparser.parse(url)
            for entry in feed.entries:
                # Intenta obtener el contenido extendido (content:encoded)
                texto = None
                if "content" in entry and entry["content"]:
                    texto = entry["content"][0].get("value")
                if not texto:
                    texto = entry.get("content:encoded")
                if not texto:
                    texto = entry.get("summary", entry.get("description", ""))

                noticia = {
                    "titulo": entry.get("title", ""),
                    "description": entry.get("summary", entry.get("description", "")),
                    "link": entry.get("link", ""),
                    "texto": texto,
                    "fecha": entry.get("published", "Fecha no disponible"),
                    "categoria": None
                }

                print(entry.keys())
                print(f"Noticia obtenida: {len(texto)} caracteres")
                noticias.append(noticia)
        except Exception as e:
            print(f"Error al obtener noticias de {url}: {e}")
    return noticias

def get_twitter_news():
    """
    Función para obtener noticias de Twitter.
    """
    # Aquí iría la lógica para obtener noticias de Twitter
    # Por ejemplo, usando Tweepy o una API similar
    pass

def get_reports():
    """
    Función para obtener informes de la API de reports.
    """
    # Aquí iría la lógica para obtener informes de la API
    # Por ejemplo, usando requests para hacer una llamada a la API
    pass

def data_market():
    """
    Función para obtener datos del mercado.
    """
    # Aquí iría la lógica para obtener datos del mercado
    # Por ejemplo, usando una API de finanzas o scraping de sitios web
    pass