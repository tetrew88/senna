"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorUnregistered
    target = ProtocolMonitorTarget()
