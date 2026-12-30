"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceAccessErrors.failedInspectProtocolDevice import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectProtocolDevice_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectProtocolDevice

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectProtocolDevice
    target = ProtocolDeviceTarget()