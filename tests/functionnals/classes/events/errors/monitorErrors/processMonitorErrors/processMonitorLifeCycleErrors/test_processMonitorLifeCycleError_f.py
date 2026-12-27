"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.processMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorLifeCycleError
    target = ProcessMonitorTarget()
