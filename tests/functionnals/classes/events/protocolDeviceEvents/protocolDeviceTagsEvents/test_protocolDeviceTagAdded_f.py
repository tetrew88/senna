"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceTagAdded
    target = ProtocolDeviceTarget()