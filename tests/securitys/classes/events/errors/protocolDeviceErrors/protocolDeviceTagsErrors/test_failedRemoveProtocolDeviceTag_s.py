"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedRemoveProtocolDeviceTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveProtocolDeviceTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveProtocolDeviceTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveProtocolDeviceTag
    target = ProtocolDeviceTarget()