"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedActivateDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateDomicileMonitor
    target = DomicileMonitorTarget()