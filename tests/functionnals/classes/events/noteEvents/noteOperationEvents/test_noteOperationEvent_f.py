"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteOperationEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteOperationEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteOperationEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteOperationEvent
    target = NoteTarget()
