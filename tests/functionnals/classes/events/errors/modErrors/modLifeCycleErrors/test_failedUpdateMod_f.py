"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedUpdateMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMod
    target = ModTarget()
