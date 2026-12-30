"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolDeviceDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolDeviceDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolDeviceDescription
    target = ProtocolDeviceTarget()