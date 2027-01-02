"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteInitialized
    target = NoteTarget()
