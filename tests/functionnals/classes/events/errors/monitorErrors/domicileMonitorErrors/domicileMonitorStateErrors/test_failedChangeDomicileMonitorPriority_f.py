"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedChangeDomicileMonitorPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeDomicileMonitorPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeDomicileMonitorPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeDomicileMonitorPriority
    target = DomicileMonitorTarget()