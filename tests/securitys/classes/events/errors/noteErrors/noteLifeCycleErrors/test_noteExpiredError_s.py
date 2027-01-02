"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.noteExpiredError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteExpiredError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteExpiredError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteExpiredError
    target = NoteTarget()
