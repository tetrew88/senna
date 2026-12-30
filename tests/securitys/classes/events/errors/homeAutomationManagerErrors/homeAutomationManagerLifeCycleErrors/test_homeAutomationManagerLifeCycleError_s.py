"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.homeAutomationManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerLifeCycleError
    target = HomeAutomationManagerTarget()