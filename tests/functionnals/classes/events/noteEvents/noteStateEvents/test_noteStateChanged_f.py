"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteStateChanged
    target = NoteTarget()
