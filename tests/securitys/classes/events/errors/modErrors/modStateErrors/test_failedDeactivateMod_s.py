"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedDeactivateMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeactivateMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeactivateMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeactivateMod
    target = ModTarget()
