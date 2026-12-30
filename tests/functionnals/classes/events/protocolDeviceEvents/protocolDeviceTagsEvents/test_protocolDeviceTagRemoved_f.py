"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceTagsEvents.protocolDeviceTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceTagRemoved
    target = ProtocolDeviceTarget()