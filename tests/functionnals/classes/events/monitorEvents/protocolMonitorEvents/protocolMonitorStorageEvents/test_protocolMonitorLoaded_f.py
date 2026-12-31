"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorStorageEvents.protocolMonitorLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorLoaded
    target = ProtocolMonitorTarget()
