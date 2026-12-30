"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.protocolDeviceActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceActiveError
    target = ProtocolDeviceTarget()