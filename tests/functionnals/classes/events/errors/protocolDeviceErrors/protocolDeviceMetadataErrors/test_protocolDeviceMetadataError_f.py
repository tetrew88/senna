"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.protocolDeviceMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceMetadataError
    target = ProtocolDeviceTarget()