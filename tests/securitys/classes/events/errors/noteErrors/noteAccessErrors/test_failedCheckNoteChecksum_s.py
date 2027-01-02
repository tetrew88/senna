"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.failedCheckNoteChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckNoteChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckNoteChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckNoteChecksum
    target = NoteTarget()
