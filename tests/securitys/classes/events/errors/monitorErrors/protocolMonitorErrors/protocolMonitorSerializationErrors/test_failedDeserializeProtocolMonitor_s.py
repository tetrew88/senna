"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.failedDeserializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeProtocolMonitor_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeProtocolMonitor

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeProtocolMonitor
    target = ProtocolMonitorTarget()
