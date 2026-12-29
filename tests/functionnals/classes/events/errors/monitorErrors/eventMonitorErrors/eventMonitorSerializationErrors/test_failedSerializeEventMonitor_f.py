"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorSerializationErrors.failedSerializeEventMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeEventMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeEventMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeEventMonitor
    target = EventMonitorTarget()
