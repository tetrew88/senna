"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentMetadataEvent
    target = SystemComponentTarget()
