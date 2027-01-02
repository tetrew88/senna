"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteDisabled
    target = NoteTarget()
