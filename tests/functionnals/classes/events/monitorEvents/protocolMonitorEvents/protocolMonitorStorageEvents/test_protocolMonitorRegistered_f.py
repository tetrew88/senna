"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorRegistered
    target = ProtocolMonitorTarget()
