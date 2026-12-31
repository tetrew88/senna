"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorSerializationEvents.protocolMonitorDeserialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorDeserialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorDeserialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorDeserialized
    target = ProtocolMonitorTarget()
