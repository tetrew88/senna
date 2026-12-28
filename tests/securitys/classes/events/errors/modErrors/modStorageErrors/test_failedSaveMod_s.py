"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedSaveMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveMod
    target = ModTarget()
