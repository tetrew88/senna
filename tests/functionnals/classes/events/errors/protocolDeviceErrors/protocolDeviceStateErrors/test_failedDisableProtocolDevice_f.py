"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedDisableProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableProtocolDevice
    target = ProtocolDeviceTarget()