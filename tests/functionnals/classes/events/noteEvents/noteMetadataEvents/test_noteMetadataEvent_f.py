"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteMetadataEvent
    target = NoteTarget()
