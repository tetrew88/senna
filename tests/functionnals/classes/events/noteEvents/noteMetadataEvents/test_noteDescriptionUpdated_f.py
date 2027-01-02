"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteDescriptionUpdated
    target = NoteTarget()
