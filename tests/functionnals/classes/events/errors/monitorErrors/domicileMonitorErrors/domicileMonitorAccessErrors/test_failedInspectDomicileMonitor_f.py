"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.failedInspectDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectDomicileMonitor
    target = DomicileMonitorTarget()