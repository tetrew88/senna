"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorUnlocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorUnlocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorUnlocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorUnlocked
    target = ProtocolMonitorTarget()
