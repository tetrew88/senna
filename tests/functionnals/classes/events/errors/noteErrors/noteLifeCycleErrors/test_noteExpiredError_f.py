"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.noteExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteExpiredError
    target = NoteTarget()
