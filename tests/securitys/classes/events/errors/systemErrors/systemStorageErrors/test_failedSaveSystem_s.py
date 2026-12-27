"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedSaveSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveSystem
    target = SystemTarget()
