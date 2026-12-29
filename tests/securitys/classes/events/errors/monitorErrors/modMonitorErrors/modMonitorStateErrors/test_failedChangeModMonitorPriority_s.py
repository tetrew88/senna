"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorStateErrors.failedChangeModMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeModMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeModMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeModMonitorPriority
    target = ModMonitorTarget()
