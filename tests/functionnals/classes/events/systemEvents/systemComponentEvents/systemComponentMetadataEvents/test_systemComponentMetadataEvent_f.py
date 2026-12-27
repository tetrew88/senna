"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentMetadataEvent
    target = SystemComponentTarget()
