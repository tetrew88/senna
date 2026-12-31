"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedInitializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeProtocolMonitor
    target = ProtocolMonitorTarget()
