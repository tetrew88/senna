"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedDisableProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableProtocolDevice
    target = ProtocolDeviceTarget()