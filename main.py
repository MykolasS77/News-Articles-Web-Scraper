from news_portals import lrt, delfi, lrytas
from helper_functions import get_articles_by_class_name, get_articles_by_css_selector
from helper_functions import driver

search = "Gitanas Nausėda"

get_articles_by_css_selector(lrytas, search)
get_articles_by_class_name(lrt, search)
get_articles_by_class_name(delfi, search)

driver.quit()
