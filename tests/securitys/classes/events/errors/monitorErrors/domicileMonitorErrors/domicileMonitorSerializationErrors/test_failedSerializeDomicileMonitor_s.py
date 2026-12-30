"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.failedSerializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeDomicileMonitor
    target = DomicileMonitorTarget()