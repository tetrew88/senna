"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceUnlockedError
    target = ProtocolDeviceTarget()