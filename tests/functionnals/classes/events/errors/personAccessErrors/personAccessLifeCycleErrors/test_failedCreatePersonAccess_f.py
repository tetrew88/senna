"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.failedCreatePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreatePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreatePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreatePersonAccess
    target = PersonAccessTarget()
