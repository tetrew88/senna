"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.noteAccessDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteAccessDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteAccessDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteAccessDenied
    target = NoteTarget()
