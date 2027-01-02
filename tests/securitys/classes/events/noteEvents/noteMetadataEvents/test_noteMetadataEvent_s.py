"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteMetadataEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteMetadataEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteMetadataEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteMetadataEvent
    target = NoteTarget()
