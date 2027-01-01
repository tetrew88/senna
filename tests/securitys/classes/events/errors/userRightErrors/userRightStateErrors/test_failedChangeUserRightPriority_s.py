"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedChangeUserRightPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeUserRightPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeUserRightPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeUserRightPriority
    target = UserRightTarget()
