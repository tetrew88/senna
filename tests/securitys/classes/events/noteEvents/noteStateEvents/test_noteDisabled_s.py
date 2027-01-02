"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteDisabled
    target = NoteTarget()
