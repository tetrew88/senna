"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteActiveError
    target = NoteTarget()
