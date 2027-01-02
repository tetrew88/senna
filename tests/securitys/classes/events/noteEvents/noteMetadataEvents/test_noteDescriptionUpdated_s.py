"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteDescriptionUpdated
    target = NoteTarget()
