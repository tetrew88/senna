"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedAuthorizeMod import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAuthorizeMod_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAuthorizeMod

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAuthorizeMod
    target = ModTarget()
