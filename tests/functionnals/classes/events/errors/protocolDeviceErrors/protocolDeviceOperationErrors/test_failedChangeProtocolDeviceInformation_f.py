"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceOperationErrors.failedChangeProtocolDeviceInformation import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeProtocolDeviceInformation_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeProtocolDeviceInformation

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeProtocolDeviceInformation
    target = ProtocolDeviceTarget()