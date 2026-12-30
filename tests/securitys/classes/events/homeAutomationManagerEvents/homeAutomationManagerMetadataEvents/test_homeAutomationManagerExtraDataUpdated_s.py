"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerExtraDataUpdated
    target = HomeAutomationManagerTarget()