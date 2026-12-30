"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorLifeCycleErrors.failedUpdateDomicileMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileMonitorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileMonitorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileMonitorTimeToLive
    target = DomicileMonitorTarget()