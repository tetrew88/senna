"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolDeviceUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolDeviceUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolDeviceUnlockedError
    target = ProtocolDeviceTarget()