"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedChangeProtocolMonitorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProtocolMonitorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProtocolMonitorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProtocolMonitorPriority
    target = ProtocolMonitorTarget()
