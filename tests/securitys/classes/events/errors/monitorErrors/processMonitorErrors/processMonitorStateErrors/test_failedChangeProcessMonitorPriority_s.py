"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedChangeProcessMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProcessMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProcessMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProcessMonitorPriority
    target = ProcessMonitorTarget()
