"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busStorageErrors.failedRegisterBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterBus
    target = BusTarget()
