"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteReopened import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteReopened_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteReopened

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteReopened
    target = NoteTarget()
