"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostSerializationEvents.hostDeserialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostDeserialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostDeserialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostDeserialized
    target = HostTarget()
