"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerSourceNameUpdated
    target = HomeAutomationManagerTarget()