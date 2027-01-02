"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteError
    target = NoteTarget()
