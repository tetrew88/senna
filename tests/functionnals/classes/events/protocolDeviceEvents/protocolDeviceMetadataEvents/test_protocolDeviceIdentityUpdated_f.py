"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceIdentityUpdated
    target = ProtocolDeviceTarget()