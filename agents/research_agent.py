from tools.search_tool import search_web
from concurrent.futures import ThreadPoolExecutor

def research(subtasks):
    with ThreadPoolExecutor() as executor:
        results = list(executor.map(search_web, subtasks))
    return " ".join([item for sublist in results for item in sublist])