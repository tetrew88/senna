"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorError
    target = ProcessMonitorTarget()
