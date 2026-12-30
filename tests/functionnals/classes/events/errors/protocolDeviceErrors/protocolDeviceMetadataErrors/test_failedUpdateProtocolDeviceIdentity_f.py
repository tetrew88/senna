"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProtocolDeviceIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProtocolDeviceIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProtocolDeviceIdentity
    target = ProtocolDeviceTarget()