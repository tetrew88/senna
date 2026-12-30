"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedLockProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockProtocolDevice
    target = ProtocolDeviceTarget()