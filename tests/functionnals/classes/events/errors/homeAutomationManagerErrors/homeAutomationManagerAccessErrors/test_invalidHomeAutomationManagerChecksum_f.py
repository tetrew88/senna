"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAccessErrors.invalidHomeAutomationManagerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidHomeAutomationManagerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidHomeAutomationManagerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidHomeAutomationManagerChecksum
    target = HomeAutomationManagerTarget()