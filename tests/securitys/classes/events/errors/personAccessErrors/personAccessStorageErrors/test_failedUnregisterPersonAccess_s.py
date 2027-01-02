"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedUnregisterPersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterPersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterPersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterPersonAccess
    target = PersonAccessTarget()
