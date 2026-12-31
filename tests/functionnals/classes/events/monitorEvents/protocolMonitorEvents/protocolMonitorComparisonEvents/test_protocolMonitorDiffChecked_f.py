"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorComparisonEvents.protocolMonitorDiffChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorDiffChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorDiffChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorDiffChecked
    target = ProtocolMonitorTarget()
