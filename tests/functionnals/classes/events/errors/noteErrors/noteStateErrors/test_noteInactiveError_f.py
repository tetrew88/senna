"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteInactiveError
    target = NoteTarget()
