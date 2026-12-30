"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedResetDomicileMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetDomicileMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetDomicileMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetDomicileMonitorTimeToLive
    target = DomicileMonitorTarget()