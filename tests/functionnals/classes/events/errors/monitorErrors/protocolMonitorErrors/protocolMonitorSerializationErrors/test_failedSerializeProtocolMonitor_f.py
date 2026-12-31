"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorSerializationErrors.failedSerializeProtocolMonitor import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeProtocolMonitor_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeProtocolMonitor

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeProtocolMonitor
    target = ProtocolMonitorTarget()
