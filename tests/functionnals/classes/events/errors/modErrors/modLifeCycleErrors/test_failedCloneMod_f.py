"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modLifeCycleErrors.failedCloneMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneMod
    target = ModTarget()
