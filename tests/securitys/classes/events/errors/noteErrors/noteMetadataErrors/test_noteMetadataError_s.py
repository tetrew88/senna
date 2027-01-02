"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.noteMetadataError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteMetadataError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteMetadataError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteMetadataError
    target = NoteTarget()
