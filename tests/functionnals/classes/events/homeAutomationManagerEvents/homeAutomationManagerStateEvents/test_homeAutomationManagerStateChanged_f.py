"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerStateChanged
    target = HomeAutomationManagerTarget()