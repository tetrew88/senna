"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.processMonitorInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorInactiveError
    target = ProcessMonitorTarget()
