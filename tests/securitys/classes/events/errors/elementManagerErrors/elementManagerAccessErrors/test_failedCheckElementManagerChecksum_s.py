"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.failedCheckElementManagerChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckElementManagerChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckElementManagerChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckElementManagerChecksum
    target = ElementManagerTarget()