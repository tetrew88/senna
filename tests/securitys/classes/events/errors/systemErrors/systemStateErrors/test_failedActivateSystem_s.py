"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemStateErrors.failedActivateSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateSystem
    target = SystemTarget()
