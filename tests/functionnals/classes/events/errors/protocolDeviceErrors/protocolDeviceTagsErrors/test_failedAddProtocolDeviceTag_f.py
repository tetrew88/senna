"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.failedAddProtocolDeviceTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProtocolDeviceTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProtocolDeviceTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProtocolDeviceTag
    target = ProtocolDeviceTarget()