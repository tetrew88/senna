"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.failedDeserializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeProtocolMonitor
    target = ProtocolMonitorTarget()
