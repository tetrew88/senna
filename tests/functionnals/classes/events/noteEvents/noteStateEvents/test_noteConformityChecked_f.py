"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteConformityChecked
    target = NoteTarget()
