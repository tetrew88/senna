"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNoteSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNoteSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNoteSourceName
    target = NoteTarget()
