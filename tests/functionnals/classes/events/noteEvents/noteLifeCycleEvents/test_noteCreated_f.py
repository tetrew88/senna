"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteCreated
    target = NoteTarget()
