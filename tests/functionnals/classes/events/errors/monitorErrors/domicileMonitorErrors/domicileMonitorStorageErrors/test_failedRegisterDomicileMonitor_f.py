"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStorageErrors.failedRegisterDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterDomicileMonitor
    target = DomicileMonitorTarget()