"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.failedDeserializeEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeEventMonitor
    target = EventMonitorTarget()
