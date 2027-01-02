"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNoteDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNoteDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNoteDescription
    target = NoteTarget()
