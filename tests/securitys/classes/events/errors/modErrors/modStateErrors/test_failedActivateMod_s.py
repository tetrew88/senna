"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedActivateMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateMod
    target = ModTarget()
