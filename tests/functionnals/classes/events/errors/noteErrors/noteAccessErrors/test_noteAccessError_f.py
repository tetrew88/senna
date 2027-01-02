"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.noteAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteAccessError
    target = NoteTarget()
