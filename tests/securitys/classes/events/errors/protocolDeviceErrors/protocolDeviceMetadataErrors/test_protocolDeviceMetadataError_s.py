"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.protocolDeviceMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceMetadataError
    target = ProtocolDeviceTarget()