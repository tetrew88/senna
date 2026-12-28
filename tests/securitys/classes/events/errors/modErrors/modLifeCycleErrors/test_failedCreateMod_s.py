"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedCreateMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateMod
    target = ModTarget()
