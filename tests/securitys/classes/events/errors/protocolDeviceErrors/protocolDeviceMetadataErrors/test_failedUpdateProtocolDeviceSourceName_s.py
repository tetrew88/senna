"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolDeviceSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolDeviceSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolDeviceSourceName
    target = ProtocolDeviceTarget()