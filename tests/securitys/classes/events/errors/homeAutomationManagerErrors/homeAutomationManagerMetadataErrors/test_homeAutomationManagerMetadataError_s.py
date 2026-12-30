"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.homeAutomationManagerMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerMetadataError
    target = HomeAutomationManagerTarget()