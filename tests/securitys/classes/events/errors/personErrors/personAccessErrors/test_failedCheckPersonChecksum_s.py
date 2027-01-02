"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personAccessErrors.failedCheckPersonChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonChecksum
    target = PersonTarget()
