"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerCreated
    target = HomeAutomationManagerTarget()