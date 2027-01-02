"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteOperationErrors.noteNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteNotFound
    target = NoteTarget()
