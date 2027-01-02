"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.invalidNoteChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidNoteChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidNoteChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidNoteChecksum
    target = NoteTarget()
