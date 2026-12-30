"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedDisableDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableDomicileMonitor
    target = DomicileMonitorTarget()