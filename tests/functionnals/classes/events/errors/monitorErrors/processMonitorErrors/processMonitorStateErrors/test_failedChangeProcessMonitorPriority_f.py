"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorStateErrors.failedChangeProcessMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProcessMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProcessMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProcessMonitorPriority
    target = ProcessMonitorTarget()
