"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNoteDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNoteDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNoteDescription
    target = NoteTarget()
