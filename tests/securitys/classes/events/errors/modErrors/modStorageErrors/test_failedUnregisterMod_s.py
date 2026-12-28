"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedUnregisterMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterMod
    target = ModTarget()
