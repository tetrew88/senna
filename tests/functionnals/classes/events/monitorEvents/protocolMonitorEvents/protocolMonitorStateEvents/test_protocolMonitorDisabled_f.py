"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorDisabled
    target = ProtocolMonitorTarget()
