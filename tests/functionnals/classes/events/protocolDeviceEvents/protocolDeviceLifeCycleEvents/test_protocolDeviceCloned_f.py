"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceCloned
    target = ProtocolDeviceTarget()