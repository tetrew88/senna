"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNoteSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNoteSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNoteSourceName
    target = NoteTarget()
