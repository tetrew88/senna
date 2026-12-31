"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorLifeCycleErrors.failedResetProtocolMonitorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetProtocolMonitorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetProtocolMonitorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetProtocolMonitorTimeToLive
    target = ProtocolMonitorTarget()
