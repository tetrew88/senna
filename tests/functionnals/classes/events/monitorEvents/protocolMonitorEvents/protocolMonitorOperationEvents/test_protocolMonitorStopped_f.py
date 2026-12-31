"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorStopped import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorStopped_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorStopped

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorStopped
    target = ProtocolMonitorTarget()
