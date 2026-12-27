"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedLoadSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadSystem
    target = SystemTarget()
