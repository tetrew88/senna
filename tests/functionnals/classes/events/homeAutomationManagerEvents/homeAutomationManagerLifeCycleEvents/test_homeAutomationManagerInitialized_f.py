"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerInitialized
    target = HomeAutomationManagerTarget()