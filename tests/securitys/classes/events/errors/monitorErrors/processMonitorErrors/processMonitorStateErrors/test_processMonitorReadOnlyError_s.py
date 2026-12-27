"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorReadOnlyError
    target = ProcessMonitorTarget()
