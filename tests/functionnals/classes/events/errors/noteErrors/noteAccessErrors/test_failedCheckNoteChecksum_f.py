"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.failedCheckNoteChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckNoteChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckNoteChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckNoteChecksum
    target = NoteTarget()
