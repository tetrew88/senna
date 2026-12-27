"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorLockedError
    target = ProcessMonitorTarget()
