"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedSaveBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveBus
    target = BusTarget()
