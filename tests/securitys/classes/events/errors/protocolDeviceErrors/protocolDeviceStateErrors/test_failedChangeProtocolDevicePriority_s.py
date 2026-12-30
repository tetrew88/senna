"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedChangeProtocolDevicePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeProtocolDevicePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeProtocolDevicePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeProtocolDevicePriority
    target = ProtocolDeviceTarget()