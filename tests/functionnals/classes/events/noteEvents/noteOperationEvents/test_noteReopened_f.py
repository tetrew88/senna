"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteOperationEvents.noteReopened import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteReopened_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteReopened

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteReopened
    target = NoteTarget()
