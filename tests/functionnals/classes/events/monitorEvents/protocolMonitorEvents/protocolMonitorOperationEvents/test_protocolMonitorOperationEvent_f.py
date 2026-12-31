"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorOperationEvent
    target = ProtocolMonitorTarget()
