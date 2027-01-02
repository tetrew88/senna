"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedDisablePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisablePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisablePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisablePersonAccess
    target = PersonAccessTarget()
