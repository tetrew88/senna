"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.failedInspectMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectMod
    target = ModTarget()
