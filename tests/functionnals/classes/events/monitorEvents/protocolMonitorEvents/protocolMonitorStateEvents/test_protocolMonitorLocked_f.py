"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorLocked
    target = ProtocolMonitorTarget()
