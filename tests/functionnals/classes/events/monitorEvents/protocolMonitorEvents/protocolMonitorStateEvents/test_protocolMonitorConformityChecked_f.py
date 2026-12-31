"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorConformityChecked
    target = ProtocolMonitorTarget()
