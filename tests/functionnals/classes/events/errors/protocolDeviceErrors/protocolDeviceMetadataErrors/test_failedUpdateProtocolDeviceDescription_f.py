"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolDeviceDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolDeviceDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolDeviceDescription
    target = ProtocolDeviceTarget()