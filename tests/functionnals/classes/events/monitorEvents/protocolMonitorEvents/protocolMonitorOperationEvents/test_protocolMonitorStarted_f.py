"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorOperationEvents.protocolMonitorStarted import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorStarted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorStarted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorStarted
    target = ProtocolMonitorTarget()
