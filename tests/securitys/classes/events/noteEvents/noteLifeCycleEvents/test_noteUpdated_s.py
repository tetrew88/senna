"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteUpdated
    target = NoteTarget()
