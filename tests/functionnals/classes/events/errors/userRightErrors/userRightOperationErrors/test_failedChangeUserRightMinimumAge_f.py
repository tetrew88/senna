"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.failedChangeUserRightMinimumAge import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserRightMinimumAge_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserRightMinimumAge

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserRightMinimumAge
    target = UserRightTarget()
