"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.notePriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_notePriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotePriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotePriorityChanged
    target = NoteTarget()
