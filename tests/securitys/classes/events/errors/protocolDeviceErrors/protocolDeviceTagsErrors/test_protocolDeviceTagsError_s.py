"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.protocolDeviceTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceTagsError
    target = ProtocolDeviceTarget()