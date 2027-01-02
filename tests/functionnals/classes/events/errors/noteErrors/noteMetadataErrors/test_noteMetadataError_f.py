"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.noteMetadataError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteMetadataError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteMetadataError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteMetadataError
    target = NoteTarget()
