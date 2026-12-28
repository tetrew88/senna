"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modOperationErrors.failedAuthorizeMod import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAuthorizeMod_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAuthorizeMod

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAuthorizeMod
    target = ModTarget()
