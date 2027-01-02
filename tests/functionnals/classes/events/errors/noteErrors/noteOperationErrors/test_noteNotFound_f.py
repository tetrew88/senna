"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteOperationErrors.noteNotFound import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteNotFound_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteNotFound

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteNotFound
    target = NoteTarget()
