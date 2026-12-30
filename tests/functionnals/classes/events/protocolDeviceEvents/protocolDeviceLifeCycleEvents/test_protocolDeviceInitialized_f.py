"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceInitialized
    target = ProtocolDeviceTarget()