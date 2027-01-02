"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteActivated
    target = NoteTarget()
