"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedActivateMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateMod
    target = ModTarget()
