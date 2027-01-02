"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedUpdateNoteTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNoteTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNoteTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNoteTimeToLive
    target = NoteTarget()
