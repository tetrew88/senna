"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedRemoveNoteTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveNoteTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveNoteTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveNoteTag
    target = NoteTarget()
