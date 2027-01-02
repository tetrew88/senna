"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedCreatePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreatePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreatePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreatePersonAccess
    target = PersonAccessTarget()
