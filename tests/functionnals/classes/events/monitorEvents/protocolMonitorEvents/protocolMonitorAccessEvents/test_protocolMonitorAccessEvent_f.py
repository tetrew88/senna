"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorAccessEvent
    target = ProtocolMonitorTarget()
