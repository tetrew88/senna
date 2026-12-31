"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.protocolMonitorEvents.protocolMonitorLifeCycleEvents.protocolMonitorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorTimeToLiveResetted
    target = ProtocolMonitorTarget()
