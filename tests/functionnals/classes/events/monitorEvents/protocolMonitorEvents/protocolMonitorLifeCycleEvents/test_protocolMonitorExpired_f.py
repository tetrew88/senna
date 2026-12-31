"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorExpired
    target = ProtocolMonitorTarget()
