"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorInitialized
    target = ProtocolMonitorTarget()
