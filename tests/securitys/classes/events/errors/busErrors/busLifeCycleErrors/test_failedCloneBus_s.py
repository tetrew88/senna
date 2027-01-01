"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.busErrors.busLifeCycleErrors.failedCloneBus import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneBus_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneBus

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneBus
    target = BusTarget()
