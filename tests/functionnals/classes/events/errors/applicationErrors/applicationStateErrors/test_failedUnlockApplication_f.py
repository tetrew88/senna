"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationStateErrors.failedUnlockApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockApplication
    target = ApplicationTarget()
