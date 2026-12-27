"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostMetadataEvent
    target = HostTarget()
