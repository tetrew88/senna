"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.failedUpdateNoteTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNoteTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNoteTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNoteTimeToLive
    target = NoteTarget()
