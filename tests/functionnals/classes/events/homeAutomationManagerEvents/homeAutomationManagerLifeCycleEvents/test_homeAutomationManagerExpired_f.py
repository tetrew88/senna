"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerExpired
    target = HomeAutomationManagerTarget()