"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedLockApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockApplication
    target = ApplicationTarget()
