"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerDescriptionUpdated
    target = HomeAutomationManagerTarget()