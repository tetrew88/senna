"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStorageErrors.failedRegisterSystem import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterSystem_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterSystem

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterSystem
    target = SystemTarget()
