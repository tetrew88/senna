"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modAccessErrors.failedInspectMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectMod
    target = ModTarget()
