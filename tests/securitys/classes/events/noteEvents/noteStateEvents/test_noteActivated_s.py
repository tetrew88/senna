"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteActivated
    target = NoteTarget()
