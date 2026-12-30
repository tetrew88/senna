"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerLocked
    target = HomeAutomationManagerTarget()