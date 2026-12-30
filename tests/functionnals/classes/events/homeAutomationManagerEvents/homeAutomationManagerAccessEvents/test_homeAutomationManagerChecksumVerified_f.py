"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerChecksumVerified
    target = HomeAutomationManagerTarget()