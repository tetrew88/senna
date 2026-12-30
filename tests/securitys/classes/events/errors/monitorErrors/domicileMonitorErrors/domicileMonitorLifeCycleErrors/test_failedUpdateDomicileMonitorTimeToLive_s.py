"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedUpdateDomicileMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileMonitorTimeToLive
    target = DomicileMonitorTarget()