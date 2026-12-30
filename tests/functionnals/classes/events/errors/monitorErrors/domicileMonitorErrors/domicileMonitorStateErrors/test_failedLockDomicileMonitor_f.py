"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedLockDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockDomicileMonitor
    target = DomicileMonitorTarget()