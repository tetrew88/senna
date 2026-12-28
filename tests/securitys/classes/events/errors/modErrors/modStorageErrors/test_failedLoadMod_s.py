"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedLoadMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadMod
    target = ModTarget()
