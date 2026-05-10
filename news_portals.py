from portal_class import Portal

lrt = Portal(
    portal_link="https://www.lrt.lt/",
    cookies_accept_x_path=None,
    open_search_field_button_xpath='//*[@id="the-header"]/div[1]/div[3]/button',
    input_field_xpath='//*[@id="quick-search"]/div[1]/div/div/div/form/input',
    click_search_button_xpath='//*[@id="quick-search"]/div[1]/div/div/div[2]/div[2]/a',
    article_grid_xpath='//*[@id="js-search"]/div/section/div/div/div',
    link_select="news__title",  # class name
)

lrytas = Portal(
    portal_link="https://www.lrytas.lt/",
    cookies_accept_x_path='//*[@id="accept-btn"]',
    open_search_field_button_xpath='//*[@id="__nuxt"]/div[2]/div[1]/div[1]/div[2]/div[2]/button/span',
    input_field_xpath='//*[@id="__nuxt"]/div[2]/div[1]/div[1]/div[2]/div[2]/div[2]/div/input',
    click_search_button_xpath='//*[@id="__nuxt"]/div[2]/div[1]/div[1]/div[2]/div[4]/div[2]/div[2]/a',
    article_grid_xpath='//*[@id="__nuxt"]/div[2]/div[2]/div/div/div[2]/div/div/div[3]/div[1]',
    link_select="[data-v-dfc18968]",  # css selector
)

delfi = Portal(
    portal_link="https://www.delfi.lt/",
    cookies_accept_x_path='//*[@id="CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll"]',
    open_search_field_button_xpath='//*[@id="__layout"]/div/header[1]/div/nav[2]/div/div/div/div/div[3]/div/div/ul/li[2]',
    input_field_xpath='//*[@id="__layout"]/div/header[1]/div/nav[2]/div/div/div/div/div[3]/div/div/div/input',
    click_search_button_xpath='//*[@id="__layout"]/div/header[1]/div/nav[2]/div/div/div/div/div[3]/div/div/div/button/span',
    article_grid_xpath='//*[@id="__layout"]/div/main/div/div/div[1]/div[3]/div[1]',
    link_select="headline-title",
)
