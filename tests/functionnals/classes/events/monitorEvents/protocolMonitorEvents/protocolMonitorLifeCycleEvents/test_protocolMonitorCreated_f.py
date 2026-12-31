"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorCreated
    target = ProtocolMonitorTarget()
