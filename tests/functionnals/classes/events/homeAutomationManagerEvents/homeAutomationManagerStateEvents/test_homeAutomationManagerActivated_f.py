"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerActivated
    target = HomeAutomationManagerTarget()