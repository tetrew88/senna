"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceDescriptionUpdated
    target = ProtocolDeviceTarget()