"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteModificationDenied
    target = NoteTarget()
