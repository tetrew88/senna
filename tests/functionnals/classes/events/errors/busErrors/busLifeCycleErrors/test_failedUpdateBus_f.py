"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedUpdateBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateBus
    target = BusTarget()
