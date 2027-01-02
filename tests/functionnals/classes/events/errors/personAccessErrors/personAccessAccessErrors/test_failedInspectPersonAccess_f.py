"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessAccessErrors.failedInspectPersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectPersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectPersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectPersonAccess
    target = PersonAccessTarget()
