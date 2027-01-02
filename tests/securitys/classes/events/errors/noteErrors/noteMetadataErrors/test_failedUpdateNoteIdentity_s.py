"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNoteIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNoteIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNoteIdentity
    target = NoteTarget()
