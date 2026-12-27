"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedLoadSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadSystem
    target = SystemTarget()
