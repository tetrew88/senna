"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedUpdateProtocolMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolMonitorTimeToLive
    target = ProtocolMonitorTarget()
