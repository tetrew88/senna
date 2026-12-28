"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMetadataEvent
    target = ModTarget()
