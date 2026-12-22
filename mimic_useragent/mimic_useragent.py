# -*- coding: utf-8 -*-
"""
It allows you to generate a random or fixed user agent based on a given *seed*.


Sources:
    * BrowserCalendar:  https://browsercalendar.com
    * Releasebot:  https://releasebot.io/

    * Firefox:  https://www.firefox.com/en-US/releases/
    * Chrome:  https://chromium.miraheze.org/wiki/Google_Chrome_version_history#Versions
    * Opera:  https://blogs.opera.com/desktop/page/21/#post-9656
    * Safari:  https://theapplewiki.com/wiki/Safari#macOS
"""

import random

import json

import os


from typing import (
    Literal,
    Dict,
    Union
)


# 2025+
MINIMUM_BROWSERS_VERSION = {
    "firefox": 134,
    "chrome": 132,
    "opera": 116,
    "safari": 18
}


class MimicUserAgent:

    PLATFORMS = ["windows", "linux", "macos"]
    BROWSERS = ["firefox", "chrome", "opera", "safari"]

    OS_PLATFORM = {
        "windows": (
            "Windows NT 6.1",  # Windows 7
            "Windows NT 6.2",  # Windows 8
            "Windows NT 6.3",  # Windows 8.1
            "Windows NT 10.0",  # Windows 10
            "Windows NT 11.0",  # Windows 11
        ),
        "linux": (
            "X11; Linux",
            "X11; Ubuntu; Linux",
        ),
        "macos": (
            "10_15_8",
            "11_7_11",
            "12_7_6",
            "13_7_8",
            "14_8_9",
            "15_8_3",
            "26_7_3",
            "27_2_1",
        )
    }

    OS_CPU = {
        "windows": (
            "x86",  # 32bit
            "Win64; x64",  # 64bit
            "WOW64",  # 32bit process on 64bit system
        ),
        "linux": (
            "i686",  # 32bit
            "x86_64",  # 64bit
            "i686 on x86_64",  # 32bit process on 64bit system
        )
    }

    DATA = os.path.join(os.path.dirname(__file__), "data.json")

    def __init__(
        self,
        seed: int = None
    ) -> None:
        """
        """
        self.seed = seed
        self.rng = random.Random(self.seed)

        self.data = self.__load_data()


    def __load_data(self) -> dict:
        """
        """
        with open(MimicUserAgent.DATA, "r") as file:
            return json.loads(file.read())

    def __choice(
        self,
        datalist: list,
    ) -> Union[Dict[str, str], str]:
        """
        """
        self.rng.seed(self.seed)
        return self.rng.choice(datalist)

    def platform(
        self,
        system: Literal["windows", "linux", "macos"] = "windows"
    ) -> str:
        """
        """
        if system == "macos":
            # self.rng.seed(self.seed)
            # os_ver = self.rng.choice(MimicUserAgent.OS_PLATFORM["macos"])
            os_ver = self.__choice(datalist=MimicUserAgent.OS_PLATFORM["macos"])
            return f"Macintosh; Intel Mac OS X {os_ver}"
        else:
            os_ver = self.__choice(datalist=MimicUserAgent.OS_PLATFORM[system])
            os_cpu = self.__choice(datalist=MimicUserAgent.OS_CPU[system])
            return f"{os_ver}; {os_cpu}"

    def __filter_versions(
        self,
        version_list: list,
        min_version: int = None,
    ) -> list:
        """
        """
        min_version = -1 if not min_version else min_version
        return [
            item
            for item in version_list
            if int(item["version"].split(".")[0]) >= min_version
        ]


    def chrome(
        self,
        system: Literal["windows", "linux", "macos"] = "windows",
        min_version: int = None,
    ) -> str:
        """
        """
        chrome_filtred = self.__filter_versions(
                                    version_list=self.data["chrome"],
                                    min_version=min_version
                                )
        if not chrome_filtred:
            return ""
        chrome_data = self.__choice(datalist=chrome_filtred)
        chrome_ver = chrome_data["version"]
        platform = self.platform(system=system)
        return f"Mozilla/5.0 ({platform}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{chrome_ver} Safari/537.36"

    def firefox(
        self,
        system: Literal["windows", "linux", "macos"] = "windows",
        min_version: int = None,
    ) -> str:
        """
        """
        firefox_filtred = self.__filter_versions(
                                    version_list=self.data["firefox"],
                                    min_version=min_version
                                )
        if not firefox_filtred:
            return ""
        firefox_data = self.__choice(datalist=firefox_filtred)
        firefox_ver = firefox_data["version"]
        platform = self.platform(system=system)
        return f"Mozilla/5.0 ({platform}; rv:{firefox_ver}) Gecko/20100101 Firefox/{firefox_ver}"

    def safari(
        self,
        min_version: int = None,
    ) -> str:
        """
        """
        safari_filtred = self.__filter_versions(
                                    version_list=self.data["safari"],
                                    min_version=min_version
                                )
        if not safari_filtred:
            return ""
        safari_data = self.__choice(datalist=safari_filtred)
        safari_ver = safari_data["version"]
        os_ver = self.platform(system="macos")
        return f"Mozilla/5.0 ({os_ver}) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/{safari_ver} Safari/605.1.15"

    def opera(
        self,
        system: Literal["windows", "linux", "macos"] = "windows",
        min_version: int = None,
    ) -> str:
        """
        """
        opera_filtred = self.__filter_versions(
                                    version_list=self.data["opera"],
                                    min_version=min_version
                                )
        if not opera_filtred:
            return ""
        opera_data = self.__choice(datalist=opera_filtred)
        os_ver = self.platform(system=system)

        opera_ver = opera_data["version"]
        chrome_ver = opera_data["engine"]
        return f"Mozilla/5.0 ({os_ver}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{chrome_ver} Safari/537.36 OPR/{opera_ver}"

    def gen(
        self,
        browser: Literal["firefox", "chrome", "opera", "safari"] = "chrome",
        system: Literal["windows", "linux", "macos"] = "windows",
        min_version: int = None,
    ) -> str:
        """
        """
        if browser == "safari":
            return self.safari(min_version=min_version)
        else:
            return self.__getattribute__(browser)(
                system=system,
                min_version=min_version
            )

    def rotate(self) -> str:
        """
        """
        browser = self.rng.choice(MimicUserAgent.BROWSERS)
        min_version = MINIMUM_BROWSERS_VERSION[browser]
        platform = self.rng.choice(MimicUserAgent.PLATFORMS)
        return self.gen(
                        browser=browser,
                        system=platform,
                        min_version=min_version,
                    )
