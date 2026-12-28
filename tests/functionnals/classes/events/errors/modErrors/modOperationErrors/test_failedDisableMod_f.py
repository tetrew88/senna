"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedDisableMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableMod
    target = ModTarget()
