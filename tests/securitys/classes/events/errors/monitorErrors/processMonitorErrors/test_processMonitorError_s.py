"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorError
    target = ProcessMonitorTarget()
