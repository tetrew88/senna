"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedInitializePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializePersonAccess
    target = PersonAccessTarget()
