"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.failedInspectPersonAccess import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectPersonAccess_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectPersonAccess

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectPersonAccess
    target = PersonAccessTarget()
