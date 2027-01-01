"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.failedInspectUserRight import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectUserRight_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectUserRight

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectUserRight
    target = UserRightTarget()
