"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedChangeUserRightPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeUserRightPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeUserRightPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeUserRightPriority
    target = UserRightTarget()
