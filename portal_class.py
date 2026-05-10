class Portal:
    def __init__(
        self,
        cookies_accept_x_path: str,
        portal_link: str,
        open_search_field_button_xpath: str,
        input_field_xpath: str,
        click_search_button_xpath: str,
        article_grid_xpath: str,
        link_select: str,
    ):
        self.portal_link = portal_link
        self.cookies_accept_xpath = cookies_accept_x_path
        self.open_search_field_button_xpath = open_search_field_button_xpath
        self.input_field_xpath = input_field_xpath
        self.click_search_button_xpath = click_search_button_xpath
        self.article_grid_xpath = article_grid_xpath
        self.link_select = link_select
