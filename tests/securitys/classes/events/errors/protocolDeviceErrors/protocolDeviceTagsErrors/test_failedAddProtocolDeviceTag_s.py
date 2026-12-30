"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedAddProtocolDeviceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProtocolDeviceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProtocolDeviceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProtocolDeviceTag
    target = ProtocolDeviceTarget()