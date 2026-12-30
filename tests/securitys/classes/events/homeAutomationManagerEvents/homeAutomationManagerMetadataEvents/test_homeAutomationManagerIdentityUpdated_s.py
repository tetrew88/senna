"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerIdentityUpdated
    target = HomeAutomationManagerTarget()