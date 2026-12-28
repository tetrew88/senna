"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedUpdateMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMod
    target = ModTarget()
