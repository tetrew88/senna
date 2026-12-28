"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedEnableMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedEnableMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedEnableMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedEnableMod
    target = ModTarget()
