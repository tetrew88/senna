"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.notePriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_notePriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotePriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotePriorityError
    target = NoteTarget()
