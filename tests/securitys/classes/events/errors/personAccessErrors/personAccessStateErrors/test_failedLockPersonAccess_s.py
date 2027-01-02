"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedLockPersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockPersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockPersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockPersonAccess
    target = PersonAccessTarget()
