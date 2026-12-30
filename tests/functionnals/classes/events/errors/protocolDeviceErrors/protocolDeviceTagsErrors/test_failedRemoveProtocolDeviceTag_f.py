"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedRemoveProtocolDeviceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveProtocolDeviceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveProtocolDeviceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveProtocolDeviceTag
    target = ProtocolDeviceTarget()