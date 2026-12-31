"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorEqualityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorEqualityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorEqualityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorEqualityChecked
    target = ProtocolMonitorTarget()
