"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedUnlockPersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockPersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockPersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockPersonAccess
    target = PersonAccessTarget()
