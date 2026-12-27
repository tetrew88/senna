"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.processMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorLifeCycleError
    target = ProcessMonitorTarget()
