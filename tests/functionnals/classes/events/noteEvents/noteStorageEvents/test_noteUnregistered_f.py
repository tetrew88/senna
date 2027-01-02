"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStorageEvents.noteUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteUnregistered
    target = NoteTarget()
