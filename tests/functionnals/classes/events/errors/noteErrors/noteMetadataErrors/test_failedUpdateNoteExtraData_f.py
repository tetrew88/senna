"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNoteExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNoteExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNoteExtraData
    target = NoteTarget()
