"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.sideBarHandle import *
from tests.commons.commonElementTests_s import *

class Test_sideBarHandle_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the SideBarHandle

            heritage:
                CommonElementTests_s
    """

    coreClass = SideBarHandle
