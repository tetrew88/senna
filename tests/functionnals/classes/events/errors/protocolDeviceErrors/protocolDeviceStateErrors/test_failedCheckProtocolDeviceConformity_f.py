"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceStateErrors.failedCheckProtocolDeviceConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckProtocolDeviceConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckProtocolDeviceConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckProtocolDeviceConformity
    target = ProtocolDeviceTarget()