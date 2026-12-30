"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceTagsErrors.protocolDeviceTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceTagsError
    target = ProtocolDeviceTarget()