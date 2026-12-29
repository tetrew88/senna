"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.sideBar import *
from tests.commons.commonElementTests_f import *

class Test_sideBar_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the SideBar

            heritage:
                CommonElementTests_f
    """

    coreClass = SideBar
