"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteInspected
    target = NoteTarget()
