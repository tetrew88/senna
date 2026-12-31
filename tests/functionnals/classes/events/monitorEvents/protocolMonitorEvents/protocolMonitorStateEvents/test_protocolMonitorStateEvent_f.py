"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorStateEvent
    target = ProtocolMonitorTarget()
