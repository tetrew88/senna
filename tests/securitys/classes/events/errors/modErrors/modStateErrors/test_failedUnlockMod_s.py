"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedUnlockMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockMod
    target = ModTarget()
