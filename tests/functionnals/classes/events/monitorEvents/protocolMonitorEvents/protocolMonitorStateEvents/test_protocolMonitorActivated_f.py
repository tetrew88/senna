"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorActivated
    target = ProtocolMonitorTarget()
