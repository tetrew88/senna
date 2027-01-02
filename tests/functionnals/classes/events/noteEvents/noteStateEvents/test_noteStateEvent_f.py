"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteStateEvent
    target = NoteTarget()
