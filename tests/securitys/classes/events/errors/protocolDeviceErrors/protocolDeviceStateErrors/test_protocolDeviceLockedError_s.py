"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceLockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceLockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceLockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceLockedError
    target = ProtocolDeviceTarget()