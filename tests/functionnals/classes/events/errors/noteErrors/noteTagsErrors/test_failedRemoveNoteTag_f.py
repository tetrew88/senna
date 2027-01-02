"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedRemoveNoteTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveNoteTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveNoteTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveNoteTag
    target = NoteTarget()
