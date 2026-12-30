"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceExtraDataUpdated
    target = ProtocolDeviceTarget()