"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedSaveMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveMod
    target = ModTarget()
