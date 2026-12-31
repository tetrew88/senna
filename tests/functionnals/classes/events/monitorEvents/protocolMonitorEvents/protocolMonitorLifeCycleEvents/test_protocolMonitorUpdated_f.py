"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorUpdated
    target = ProtocolMonitorTarget()
