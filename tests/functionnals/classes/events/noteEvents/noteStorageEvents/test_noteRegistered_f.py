"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteRegistered
    target = NoteTarget()
