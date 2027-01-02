"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedInitializePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializePersonAccess
    target = PersonAccessTarget()
