"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteCompleted import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteCompleted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteCompleted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteCompleted
    target = NoteTarget()
