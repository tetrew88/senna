"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerAccessEvents.homeAutomationManagerChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerChecksumVerified
    target = HomeAutomationManagerTarget()