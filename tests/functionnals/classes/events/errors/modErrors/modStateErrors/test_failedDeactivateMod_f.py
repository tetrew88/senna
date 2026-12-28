"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modStateErrors.failedDeactivateMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeactivateMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeactivateMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeactivateMod
    target = ModTarget()
