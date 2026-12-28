"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedInitializeMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeMod
    target = ModTarget()
