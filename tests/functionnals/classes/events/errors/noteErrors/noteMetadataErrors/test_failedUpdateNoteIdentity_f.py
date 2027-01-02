"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteMetadataErrors.failedUpdateNoteIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNoteIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNoteIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNoteIdentity
    target = NoteTarget()
