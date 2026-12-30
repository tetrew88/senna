"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.failedInspectProtocolDevice import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectProtocolDevice_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectProtocolDevice

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectProtocolDevice
    target = ProtocolDeviceTarget()