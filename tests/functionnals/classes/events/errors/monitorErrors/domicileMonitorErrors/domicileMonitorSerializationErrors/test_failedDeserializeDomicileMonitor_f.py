"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.failedDeserializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeDomicileMonitor
    target = DomicileMonitorTarget()