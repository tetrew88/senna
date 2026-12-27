"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorStateError import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorStateError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorStateError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorStateError
    target = ProcessMonitorTarget()
