"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorCloned
    target = ProtocolMonitorTarget()
