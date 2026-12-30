"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.failedDeserializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeDomicileMonitor
    target = DomicileMonitorTarget()