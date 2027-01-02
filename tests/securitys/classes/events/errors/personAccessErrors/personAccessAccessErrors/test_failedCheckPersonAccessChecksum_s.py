"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.failedCheckPersonAccessChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckPersonAccessChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckPersonAccessChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckPersonAccessChecksum
    target = PersonAccessTarget()
