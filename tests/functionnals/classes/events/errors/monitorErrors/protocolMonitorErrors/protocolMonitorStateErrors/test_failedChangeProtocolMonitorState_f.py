"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedChangeProtocolMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProtocolMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProtocolMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProtocolMonitorState
    target = ProtocolMonitorTarget()
