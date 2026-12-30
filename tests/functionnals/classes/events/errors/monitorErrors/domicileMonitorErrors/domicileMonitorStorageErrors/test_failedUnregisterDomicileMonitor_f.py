"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedUnregisterDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterDomicileMonitor
    target = DomicileMonitorTarget()