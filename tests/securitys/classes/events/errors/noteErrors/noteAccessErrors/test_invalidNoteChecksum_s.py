"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.invalidNoteChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidNoteChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidNoteChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidNoteChecksum
    target = NoteTarget()
