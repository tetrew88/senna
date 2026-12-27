"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostSerialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostSerialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostSerialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostSerialized
    target = HostTarget()
