"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.failedCheckPersonAccessChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckPersonAccessChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckPersonAccessChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckPersonAccessChecksum
    target = PersonAccessTarget()
