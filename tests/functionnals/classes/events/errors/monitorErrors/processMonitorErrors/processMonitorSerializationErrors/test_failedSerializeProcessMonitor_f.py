"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.failedSerializeProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProcessMonitor
    target = ProcessMonitorTarget()
