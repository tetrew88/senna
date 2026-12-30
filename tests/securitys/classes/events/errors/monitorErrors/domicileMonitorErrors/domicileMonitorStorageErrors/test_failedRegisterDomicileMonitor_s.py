"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedRegisterDomicileMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterDomicileMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterDomicileMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterDomicileMonitor
    target = DomicileMonitorTarget()