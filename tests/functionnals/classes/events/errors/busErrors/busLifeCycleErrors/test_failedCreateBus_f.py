"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedCreateBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateBus
    target = BusTarget()
