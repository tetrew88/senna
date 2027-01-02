"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteCloned
    target = NoteTarget()
