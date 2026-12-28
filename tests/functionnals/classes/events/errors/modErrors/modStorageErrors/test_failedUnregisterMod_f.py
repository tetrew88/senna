"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedUnregisterMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterMod
    target = ModTarget()
