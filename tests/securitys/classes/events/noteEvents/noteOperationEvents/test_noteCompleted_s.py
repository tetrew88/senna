"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteCompleted import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteCompleted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteCompleted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteCompleted
    target = NoteTarget()
