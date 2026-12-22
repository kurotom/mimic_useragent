# -*- coding: utf-8 -*-
"""
Tests `mimic_useragent`
"""

import unittest
import re

from mimic_useragent import MimicUserAgent


class TestMimicUserAgent(unittest.TestCase):

    def __init__(self, *args, **kwargs) -> None:
        """
        """
        super(TestMimicUserAgent, self).__init__(*args, **kwargs)
        self.mimicuseragent = MimicUserAgent(seed=None)
        self.mimicuseragentPersistent = MimicUserAgent(seed=1)

    def test_random_ua(self):
        ua = self.mimicuseragent.firefox()
        self.assertTrue(ua)
        ua = self.mimicuseragent.chrome()
        self.assertTrue(ua)
        ua = self.mimicuseragent.opera()
        self.assertTrue(ua)
        ua = self.mimicuseragent.safari()
        self.assertTrue(ua)

    def test_persistence(self):
        string = 'Mozilla/5.0 (Windows NT 6.2; x86; rv:32.0) Gecko/20100101 Firefox/32.0'
        self.assertEqual(self.mimicuseragentPersistent.firefox(), string)

    def test_min_version(self):
        string = self.mimicuseragentPersistent.firefox(min_version=100)
        r = re.findall(r'Firefox/(\d+.\d+\.\d+|\d+\.\d+|\d+)', string)
        self.assertTrue(r)
        self.assertEqual(r[0], "108.0")

        string = self.mimicuseragentPersistent.chrome(min_version=160)
        r = re.findall(r'Chrome/(\d+.\d+\.\d+|\d+\.\d+|\d+)', string)
        self.assertTrue(r)
        self.assertEqual(r[0], "160")

        string = self.mimicuseragentPersistent.opera(min_version=142)
        r = re.findall(r'OPR/(\d+.\d+\.\d+|\d+\.\d+|\d+)', string)
        self.assertTrue(r)
        self.assertEqual(r[0], "142")

        string = self.mimicuseragentPersistent.safari(min_version=27)
        r = re.findall(r'Version/(\d+.\d+\.\d+|\d+\.\d+|\d+)', string)
        self.assertTrue(r)
        self.assertEqual(r[0], "27.1")

    def test_gen(self):
        ua = self.mimicuseragent.gen(browser="firefox",system="linux",min_version=100)
        self.assertTrue(ua)
        self.assertTrue("Firefox" in ua)

        ua = self.mimicuseragent.gen(browser="safari",system="linux",min_version=27)
        self.assertTrue(ua)
        self.assertTrue("Version" in ua)

        ua = self.mimicuseragent.gen(browser="chrome",system="macos",min_version=100)
        self.assertTrue(ua)
        self.assertTrue("Chrome" in ua)

        ua = self.mimicuseragent.gen(browser="opera",system="windows",min_version=100)
        self.assertTrue(ua)
        self.assertTrue("OPR" in ua)


    def test_min_version_invalid(self):
        browsers = [
                    "firefox",
                    "chrome",
                    "opera",
                    "safari"
                ]

        results = [
            bool(
                self.mimicuseragent.__getattribute__(
                                                        browser
                                                    )(min_version=100000)
            )
            for browser in browsers
        ]
        self.assertFalse(all(results))

    def test_rotate(self):
        ua = self.mimicuseragent.rotate()
        self.assertTrue(ua)
        bools = [
            x in ua
            for x in ["Firefox/", "OPR/", "Chrome/", "Version/"]
        ]
        self.assertTrue(any(bools))
        # self.assertTrue(False)



if __name__ == '__main__':
    unittest.main()
