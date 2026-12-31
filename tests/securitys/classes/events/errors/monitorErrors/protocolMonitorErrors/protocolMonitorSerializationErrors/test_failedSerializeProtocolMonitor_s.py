"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.failedSerializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeProtocolMonitor
    target = ProtocolMonitorTarget()
