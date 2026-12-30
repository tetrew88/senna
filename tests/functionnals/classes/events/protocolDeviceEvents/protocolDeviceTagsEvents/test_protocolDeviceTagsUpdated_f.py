"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceTagsUpdated
    target = ProtocolDeviceTarget()