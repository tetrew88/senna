"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedDisableMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableMod
    target = ModTarget()
