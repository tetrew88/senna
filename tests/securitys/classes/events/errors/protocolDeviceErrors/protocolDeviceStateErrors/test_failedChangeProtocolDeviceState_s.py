"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedChangeProtocolDeviceState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProtocolDeviceState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProtocolDeviceState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProtocolDeviceState
    target = ProtocolDeviceTarget()