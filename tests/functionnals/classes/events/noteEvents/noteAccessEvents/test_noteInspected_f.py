"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteInspected
    target = NoteTarget()
