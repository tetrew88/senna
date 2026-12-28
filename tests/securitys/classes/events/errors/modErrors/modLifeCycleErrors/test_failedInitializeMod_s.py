"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedInitializeMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeMod
    target = ModTarget()
