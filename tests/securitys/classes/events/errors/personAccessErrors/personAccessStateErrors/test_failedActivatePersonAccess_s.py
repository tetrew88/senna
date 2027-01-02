"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStateErrors.failedActivatePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivatePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivatePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivatePersonAccess
    target = PersonAccessTarget()
