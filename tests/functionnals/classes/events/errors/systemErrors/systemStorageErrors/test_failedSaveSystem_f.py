"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedSaveSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveSystem
    target = SystemTarget()
