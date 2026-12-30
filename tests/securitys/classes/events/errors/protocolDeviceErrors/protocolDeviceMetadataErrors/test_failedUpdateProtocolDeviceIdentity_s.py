"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProtocolDeviceIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProtocolDeviceIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProtocolDeviceIdentity
    target = ProtocolDeviceTarget()