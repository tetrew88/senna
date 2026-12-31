"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedCloneProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneProtocolMonitor
    target = ProtocolMonitorTarget()
