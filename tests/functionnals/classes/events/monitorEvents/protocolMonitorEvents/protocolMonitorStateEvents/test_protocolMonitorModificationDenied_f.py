"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStateEvents.protocolMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorModificationDenied
    target = ProtocolMonitorTarget()
