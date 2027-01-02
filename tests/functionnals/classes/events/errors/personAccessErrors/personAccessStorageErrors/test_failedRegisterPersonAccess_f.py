"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedRegisterPersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterPersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterPersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterPersonAccess
    target = PersonAccessTarget()
