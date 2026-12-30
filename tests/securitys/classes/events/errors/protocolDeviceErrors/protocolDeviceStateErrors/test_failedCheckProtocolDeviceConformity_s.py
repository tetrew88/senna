"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedCheckProtocolDeviceConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckProtocolDeviceConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckProtocolDeviceConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckProtocolDeviceConformity
    target = ProtocolDeviceTarget()