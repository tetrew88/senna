"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedResetNoteTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetNoteTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetNoteTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetNoteTimeToLive
    target = NoteTarget()
