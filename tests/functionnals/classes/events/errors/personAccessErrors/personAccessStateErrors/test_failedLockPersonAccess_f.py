"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedLockPersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockPersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockPersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockPersonAccess
    target = PersonAccessTarget()
