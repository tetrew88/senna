"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemMetadataEvent
    target = SystemTarget()
