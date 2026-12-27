"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorInactiveError
    target = ProcessMonitorTarget()
