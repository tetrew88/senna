"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerLifeCycleErrors.homeAutomationManagerLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerLifeCycleError
    target = HomeAutomationManagerTarget()