"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedCreateProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateProtocolMonitor
    target = ProtocolMonitorTarget()
