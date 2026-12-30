"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerMetadataEvent
    target = HomeAutomationManagerTarget()