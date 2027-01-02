"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedLoadPersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadPersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadPersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadPersonAccess
    target = PersonAccessTarget()
