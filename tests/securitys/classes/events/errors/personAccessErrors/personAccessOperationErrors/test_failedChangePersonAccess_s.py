"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.failedChangePersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangePersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangePersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangePersonAccess
    target = PersonAccessTarget()
