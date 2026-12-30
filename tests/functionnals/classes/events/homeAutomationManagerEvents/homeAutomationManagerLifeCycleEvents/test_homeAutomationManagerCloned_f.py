"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerCloned
    target = HomeAutomationManagerTarget()