"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorActiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorActiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorActiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorActiveError
    target = ProcessMonitorTarget()
