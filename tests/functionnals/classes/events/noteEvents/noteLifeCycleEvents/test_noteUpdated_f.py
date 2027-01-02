"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteUpdated
    target = NoteTarget()
