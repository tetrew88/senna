"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.inputs.sideBarHandle import *
from tests.commons.commonElementTests_f import *

class Test_sideBarHandle_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the SideBarHandle

            heritage:
                CommonElementTests_f
    """

    coreClass = SideBarHandle
