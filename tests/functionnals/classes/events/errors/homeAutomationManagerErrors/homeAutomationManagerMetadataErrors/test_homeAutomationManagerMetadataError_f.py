"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.homeAutomationManagerMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerMetadataError
    target = HomeAutomationManagerTarget()