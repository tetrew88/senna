"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.invalidHomeAutomationManagerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidHomeAutomationManagerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidHomeAutomationManagerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidHomeAutomationManagerChecksum
    target = HomeAutomationManagerTarget()