"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorOperationErrors.failedStartDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedStartDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedStartDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedStartDomicileMonitor
    target = DomicileMonitorTarget()