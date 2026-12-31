"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedChangeProtocolMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProtocolMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProtocolMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProtocolMonitorState
    target = ProtocolMonitorTarget()
