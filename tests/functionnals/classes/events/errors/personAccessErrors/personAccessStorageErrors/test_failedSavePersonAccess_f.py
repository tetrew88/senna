"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedSavePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSavePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSavePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSavePersonAccess
    target = PersonAccessTarget()
