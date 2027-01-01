"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedRegisterBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterBus
    target = BusTarget()
