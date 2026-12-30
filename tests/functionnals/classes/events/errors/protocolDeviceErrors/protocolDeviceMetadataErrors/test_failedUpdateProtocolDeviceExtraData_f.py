"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolDeviceExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolDeviceExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolDeviceExtraData
    target = ProtocolDeviceTarget()