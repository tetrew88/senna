"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedUpdateProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolMonitor
    target = ProtocolMonitorTarget()
