"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNoteExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNoteExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNoteExtraData
    target = NoteTarget()
