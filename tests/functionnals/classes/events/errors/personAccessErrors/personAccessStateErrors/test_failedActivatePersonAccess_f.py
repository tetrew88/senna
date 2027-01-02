"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedActivatePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivatePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivatePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivatePersonAccess
    target = PersonAccessTarget()
