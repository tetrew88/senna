"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.applicationWidget import *
from tests.commons.commonElementTests_f import *

class Test_applicationWidget_f(CommonElementTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationWidget

            heritage:
                CommonElementTests_f
    """

    coreClass = ApplicationWidget
    values = {"waitingText": "stopped"}
