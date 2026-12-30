"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerDisabled
    target = HomeAutomationManagerTarget()