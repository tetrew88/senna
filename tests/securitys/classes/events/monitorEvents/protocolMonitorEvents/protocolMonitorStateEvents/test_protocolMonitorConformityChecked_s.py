"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorConformityChecked
    target = ProtocolMonitorTarget()
