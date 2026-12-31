"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorPriorityChanged
    target = ProtocolMonitorTarget()
