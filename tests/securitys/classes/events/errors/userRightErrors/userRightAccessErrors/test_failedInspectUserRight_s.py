"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightAccessErrors.failedInspectUserRight import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectUserRight_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectUserRight

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectUserRight
    target = UserRightTarget()
