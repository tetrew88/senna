"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightStateErrors.failedCheckUserRightConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckUserRightConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckUserRightConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckUserRightConformity
    target = UserRightTarget()
