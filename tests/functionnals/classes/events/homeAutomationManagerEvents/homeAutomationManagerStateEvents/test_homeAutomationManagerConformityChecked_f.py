"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerConformityChecked
    target = HomeAutomationManagerTarget()