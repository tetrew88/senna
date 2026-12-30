"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedActivateDomicileMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateDomicileMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateDomicileMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateDomicileMonitor
    target = DomicileMonitorTarget()