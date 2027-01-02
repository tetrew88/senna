"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedUpdatePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonAccess
    target = PersonAccessTarget()
