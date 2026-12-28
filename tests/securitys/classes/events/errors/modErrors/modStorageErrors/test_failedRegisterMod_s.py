"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedRegisterMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterMod
    target = ModTarget()
