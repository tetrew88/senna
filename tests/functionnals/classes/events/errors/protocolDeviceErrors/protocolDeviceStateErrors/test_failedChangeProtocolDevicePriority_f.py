"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedChangeProtocolDevicePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProtocolDevicePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProtocolDevicePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProtocolDevicePriority
    target = ProtocolDeviceTarget()