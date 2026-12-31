"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorStateChanged
    target = ProtocolMonitorTarget()
