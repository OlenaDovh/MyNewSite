from datetime import date
from django.http import HttpResponse, HttpRequest
from django.shortcuts import render
from django.views import View


def home(request: HttpRequest) -> HttpResponse:
    """Defines main page"""
    return render(request, 'home.html')


def about(request: HttpRequest) -> HttpResponse:
    """Defines about page"""
    slogans = {
        "slogan_1": "For the Love of Play",
        "slogan_2": "Strength in Diversity",
        "slogan_3": "Boundless Curiosity"
    }
    return render(request, 'about.html', slogans)


class ContactView(View):
    """Defines contact page"""

    def get(self, request: HttpRequest) -> HttpResponse:
        """Describes service page"""
        return render(request, "contact.html")


class ServiceView(View):
    """Defines service page"""

    def get(self, request: HttpRequest) -> HttpResponse:
        """Describes service page"""
        services = [
            {
                "title": "<u>World of Warcraft<u>",
                "description": "Massively Multiplayer RPG - Limited Edition",
                "price": 999.00,
                "image": "https://blz-contentstack-images.akamaized.net/v3/assets/bltf408a0557f4e4998/blt80af93933ab07df3/68b8bf2d804a9776216cd63e/Midnight_keyart.png",
                "link": "https://www.blizzard.com/"
            },
            {
                "title": "Diablo IV: Lord of Hatred",
                "description": "Action RPG",
                "price": 3799.00,
                "image": "https://blz-contentstack-images.akamaized.net/v3/assets/bltf408a0557f4e4998/blt167507eeda4c77b7/690aba9810863b568c949408/DIA_DIV_Helix_UE_SKU_BNET_Product_Page_1920x1080_GG01.jpg",
                "link": "https://www.blizzard.com/"
            },
            {
                "title": "Call of Duty: Black Ops 7",
                "description": "Action Shooter",
                "price": 2209.35,
                "image": "https://blz-contentstack-images.akamaized.net/v3/assets/bltf408a0557f4e4998/blt9bdfb69d595cbdc3/682fa7092da99c1977a85c6b/-Bnet_Game-Content_UI_(Phoenix)-EN-1920x1080-Textless_(9).jpg",
                "link": "https://www.blizzard.com/"
            },
            {
                "title": "Overwatch",
                "description": "Team-Based Action Game",
                "price": '',
                "image": "https://blz-contentstack-images.akamaized.net/v3/assets/bltf408a0557f4e4998/blte66fccdb1a537a1b/69865f2c9fc49194069a1677/shop_browsing_card_ow_26_s1_ubp.webp",
                "link": "https://www.blizzard.com/"
            },
            {
                "title": "Hearthstone",
                "description": "Strategy Card Game",
                "image": "https://blz-contentstack-images.akamaized.net/v3/assets/bltf408a0557f4e4998/bltc5eb32c4564c5d23/68fbb8c53ec6f32f01703d72/HS_34p0_AtTW_NowLive_PHX-Gametab-Carousel-Standard-1920x1080_LZO01.png",
                "link": "https://www.blizzard.com/"
            },
            {
                "title": "Crash Bandicoot 4",
                "description": "Platformer",
                "price": 678.50,
                "image": "",
                "link": ""
            },
            {
                "title": "DOOM: The Dark Ages",
                "description": "Action Shooter",
                "price": 3495.00,
                "image": "https://blz-contentstack-images.akamaized.net/v3/assets/bltf408a0557f4e4998/bltc5face49eea05c7e/67ca48cb4b61d73198918ba6/shop_product_feature_card_aries_standard.webp"
            },
            {
                "title": "Avowed",
                "description": "First-person Fantasy RPG",
                "price": 1899.00,
                "image": "https://blz-contentstack-images.akamaized.net/v3/assets/bltf408a0557f4e4998/bltc55fe652129f81d7/67351ac32630de327a22759f/phx_notification_browsing_card_avowed.webp"
            },
        ]

        button_links = {
            "download_for_win": "https://download.battle.net/en-us?product=bnetdesk&platform=windows",
            "download_for_mob": "https://download.battle.net/en-us/mobile"
        }

        context = {
            "services": services,
            "button_links": button_links,
            "today": date.today()
        }

        return render(request, "services.html", context)
