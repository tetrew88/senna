"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedUpdateProtocolDeviceTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolDeviceTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolDeviceTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolDeviceTags
    target = ProtocolDeviceTarget()