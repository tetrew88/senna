"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busAccessErrors.failedInspectBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectBus
    target = BusTarget()
