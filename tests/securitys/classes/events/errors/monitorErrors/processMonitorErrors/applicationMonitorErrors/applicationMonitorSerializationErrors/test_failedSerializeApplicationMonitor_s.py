"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.failedSerializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeApplicationMonitor
    target = ApplicationMonitorTarget()
