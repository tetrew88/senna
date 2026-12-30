"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceSourceNameUpdated
    target = ProtocolDeviceTarget()