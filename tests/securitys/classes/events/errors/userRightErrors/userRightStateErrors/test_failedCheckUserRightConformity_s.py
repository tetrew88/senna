"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedCheckUserRightConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckUserRightConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckUserRightConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckUserRightConformity
    target = UserRightTarget()
