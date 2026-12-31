"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorSaved
    target = ProtocolMonitorTarget()
