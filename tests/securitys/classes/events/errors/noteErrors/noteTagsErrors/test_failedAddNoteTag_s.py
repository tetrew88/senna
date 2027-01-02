"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedAddNoteTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddNoteTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddNoteTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddNoteTag
    target = NoteTarget()
