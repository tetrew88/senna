"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedLockMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockMod
    target = ModTarget()
