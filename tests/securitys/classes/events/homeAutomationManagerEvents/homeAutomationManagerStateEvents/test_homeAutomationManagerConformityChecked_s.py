"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerConformityChecked
    target = HomeAutomationManagerTarget()