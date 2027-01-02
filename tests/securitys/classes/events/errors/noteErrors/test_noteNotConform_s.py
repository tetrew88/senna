"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteNotConform
    target = NoteTarget()
