"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorAccessErrors.processMonitorAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorAccessError
    target = ProcessMonitorTarget()
