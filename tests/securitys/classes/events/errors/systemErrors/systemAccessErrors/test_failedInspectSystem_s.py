"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemAccessErrors.failedInspectSystem import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectSystem_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectSystem

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectSystem
    target = SystemTarget()
