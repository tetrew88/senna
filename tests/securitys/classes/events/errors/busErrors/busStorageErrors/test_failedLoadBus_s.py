"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedLoadBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadBus
    target = BusTarget()
