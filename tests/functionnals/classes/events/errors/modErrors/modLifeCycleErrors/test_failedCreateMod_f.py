"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedCreateMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateMod
    target = ModTarget()
