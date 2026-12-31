"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorEvent
    target = ProtocolMonitorTarget()
