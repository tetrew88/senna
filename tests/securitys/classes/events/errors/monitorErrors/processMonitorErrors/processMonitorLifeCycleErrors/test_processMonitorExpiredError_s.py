"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.processMonitorExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorExpiredError
    target = ProcessMonitorTarget()
