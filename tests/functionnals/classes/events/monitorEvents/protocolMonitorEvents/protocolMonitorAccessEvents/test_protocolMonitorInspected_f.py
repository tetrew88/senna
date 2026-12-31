"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorAccessEvents.protocolMonitorInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorInspected
    target = ProtocolMonitorTarget()
