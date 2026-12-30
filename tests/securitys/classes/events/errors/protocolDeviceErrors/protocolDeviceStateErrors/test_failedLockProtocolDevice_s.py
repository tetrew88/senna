"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedLockProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockProtocolDevice
    target = ProtocolDeviceTarget()