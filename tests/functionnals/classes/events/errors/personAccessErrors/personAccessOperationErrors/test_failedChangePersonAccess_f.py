"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessOperationErrors.failedChangePersonAccess import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangePersonAccess_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangePersonAccess

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangePersonAccess
    target = PersonAccessTarget()
