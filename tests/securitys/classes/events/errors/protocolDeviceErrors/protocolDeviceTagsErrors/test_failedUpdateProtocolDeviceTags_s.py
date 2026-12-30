"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedUpdateProtocolDeviceTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolDeviceTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolDeviceTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolDeviceTags
    target = ProtocolDeviceTarget()