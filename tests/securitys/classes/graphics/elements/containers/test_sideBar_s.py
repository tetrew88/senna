"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.sideBar import *
from tests.commons.commonElementTests_s import *

class Test_sideBar_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the SideBar

            heritage:
                CommonElementTests_s
    """

    coreClass = SideBar
