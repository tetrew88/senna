"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedEnableMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedEnableMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedEnableMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedEnableMod
    target = ModTarget()
