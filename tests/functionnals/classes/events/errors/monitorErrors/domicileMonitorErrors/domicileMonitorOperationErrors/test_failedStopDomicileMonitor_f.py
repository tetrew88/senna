"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedStopDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStopDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStopDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStopDomicileMonitor
    target = DomicileMonitorTarget()