"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.processMonitorExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorExpiredError
    target = ProcessMonitorTarget()
