"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorSerializationErrors.failedDeserializeProcessMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProcessMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProcessMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProcessMonitor
    target = ProcessMonitorTarget()
