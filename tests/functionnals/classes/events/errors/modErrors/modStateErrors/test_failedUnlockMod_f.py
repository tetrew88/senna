"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedUnlockMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockMod
    target = ModTarget()
