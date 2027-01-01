"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedCloneBus import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneBus_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneBus

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneBus
    target = BusTarget()
