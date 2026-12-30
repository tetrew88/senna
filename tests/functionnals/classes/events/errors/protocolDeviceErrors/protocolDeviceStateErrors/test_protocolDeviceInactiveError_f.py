"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceInactiveError
    target = ProtocolDeviceTarget()