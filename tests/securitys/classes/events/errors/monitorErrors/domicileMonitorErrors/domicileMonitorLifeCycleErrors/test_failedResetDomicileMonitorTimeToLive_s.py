"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedResetDomicileMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetDomicileMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetDomicileMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetDomicileMonitorTimeToLive
    target = DomicileMonitorTarget()