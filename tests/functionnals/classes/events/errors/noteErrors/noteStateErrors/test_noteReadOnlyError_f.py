"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteReadOnlyError
    target = NoteTarget()
