"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorSerializationErrors.failedSerializeDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeDomicileMonitor
    target = DomicileMonitorTarget()