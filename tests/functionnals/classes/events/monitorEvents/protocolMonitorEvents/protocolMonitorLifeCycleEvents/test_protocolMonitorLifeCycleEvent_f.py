"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorLifeCycleEvent
    target = ProtocolMonitorTarget()
