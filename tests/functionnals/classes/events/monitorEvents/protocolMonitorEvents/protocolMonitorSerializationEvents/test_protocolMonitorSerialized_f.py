"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorSerialized
    target = ProtocolMonitorTarget()
