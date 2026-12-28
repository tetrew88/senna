"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedRegisterMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterMod
    target = ModTarget()
