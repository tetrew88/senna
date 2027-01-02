"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessStorageErrors.failedLoadPersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadPersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadPersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadPersonAccess
    target = PersonAccessTarget()
