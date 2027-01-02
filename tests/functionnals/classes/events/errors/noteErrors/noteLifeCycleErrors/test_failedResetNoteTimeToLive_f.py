"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedResetNoteTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetNoteTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetNoteTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetNoteTimeToLive
    target = NoteTarget()
