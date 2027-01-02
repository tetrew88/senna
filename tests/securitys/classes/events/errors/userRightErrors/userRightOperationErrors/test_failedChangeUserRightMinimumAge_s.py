"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightOperationErrors.failedChangeUserRightMinimumAge import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserRightMinimumAge_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserRightMinimumAge

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserRightMinimumAge
    target = UserRightTarget()
