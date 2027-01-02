"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.noteReadOnlyError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteReadOnlyError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteReadOnlyError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteReadOnlyError
    target = NoteTarget()
