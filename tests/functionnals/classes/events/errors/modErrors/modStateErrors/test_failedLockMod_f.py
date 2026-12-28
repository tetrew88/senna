"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedLockMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockMod
    target = ModTarget()
