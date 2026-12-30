"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedUnlockProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockProtocolDevice
    target = ProtocolDeviceTarget()