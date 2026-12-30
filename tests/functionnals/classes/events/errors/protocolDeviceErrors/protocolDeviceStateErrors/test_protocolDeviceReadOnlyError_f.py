"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceReadOnlyError
    target = ProtocolDeviceTarget()