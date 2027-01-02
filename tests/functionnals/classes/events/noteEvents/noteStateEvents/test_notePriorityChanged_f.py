"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.notePriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_notePriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotePriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotePriorityChanged
    target = NoteTarget()
