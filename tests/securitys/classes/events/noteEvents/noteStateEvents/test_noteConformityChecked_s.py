"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteConformityChecked
    target = NoteTarget()
