"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedUnlockApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockApplication
    target = ApplicationTarget()
