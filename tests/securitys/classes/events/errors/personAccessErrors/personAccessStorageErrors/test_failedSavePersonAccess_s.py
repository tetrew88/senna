"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedSavePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSavePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSavePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSavePersonAccess
    target = PersonAccessTarget()
