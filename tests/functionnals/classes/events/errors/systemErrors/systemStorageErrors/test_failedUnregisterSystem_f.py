"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedUnregisterSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterSystem
    target = SystemTarget()
