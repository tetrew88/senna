"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedCloneMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneMod
    target = ModTarget()
