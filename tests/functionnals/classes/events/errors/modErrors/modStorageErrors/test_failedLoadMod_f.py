"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStorageErrors.failedLoadMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadMod
    target = ModTarget()
