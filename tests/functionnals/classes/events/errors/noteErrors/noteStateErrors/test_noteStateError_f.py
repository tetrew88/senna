"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteStateError
    target = NoteTarget()
