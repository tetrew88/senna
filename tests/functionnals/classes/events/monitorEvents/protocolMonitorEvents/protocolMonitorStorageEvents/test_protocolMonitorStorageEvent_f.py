"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorStorageEvent
    target = ProtocolMonitorTarget()
