"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteLoaded
    target = NoteTarget()
