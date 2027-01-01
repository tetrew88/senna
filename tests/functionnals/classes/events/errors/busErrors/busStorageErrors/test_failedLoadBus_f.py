"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedLoadBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadBus
    target = BusTarget()
