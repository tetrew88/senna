"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolDeviceExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolDeviceExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolDeviceExpired
    target = ProtocolDeviceTarget()