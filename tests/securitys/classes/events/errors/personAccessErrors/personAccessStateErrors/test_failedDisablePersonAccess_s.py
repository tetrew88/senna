"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedDisablePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisablePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisablePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisablePersonAccess
    target = PersonAccessTarget()
