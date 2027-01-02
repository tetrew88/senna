"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedAddNoteTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddNoteTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddNoteTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddNoteTag
    target = NoteTarget()
