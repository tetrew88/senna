"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedUpdatePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdatePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdatePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdatePersonAccess
    target = PersonAccessTarget()
