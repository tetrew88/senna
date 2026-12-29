"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.failedDeserializeApplicationMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeApplicationMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeApplicationMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeApplicationMonitor
    target = ApplicationMonitorTarget()
