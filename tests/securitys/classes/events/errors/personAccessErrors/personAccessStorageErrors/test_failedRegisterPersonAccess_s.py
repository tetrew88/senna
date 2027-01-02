"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedRegisterPersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterPersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterPersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterPersonAccess
    target = PersonAccessTarget()
