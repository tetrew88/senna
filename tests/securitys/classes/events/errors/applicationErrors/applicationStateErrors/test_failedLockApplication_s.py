"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedLockApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockApplication
    target = ApplicationTarget()
