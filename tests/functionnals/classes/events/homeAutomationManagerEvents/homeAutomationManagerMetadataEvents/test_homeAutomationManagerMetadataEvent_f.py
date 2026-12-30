"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerMetadataEvent
    target = HomeAutomationManagerTarget()