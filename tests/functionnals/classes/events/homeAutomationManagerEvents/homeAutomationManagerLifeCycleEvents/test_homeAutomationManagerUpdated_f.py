"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerUpdated
    target = HomeAutomationManagerTarget()