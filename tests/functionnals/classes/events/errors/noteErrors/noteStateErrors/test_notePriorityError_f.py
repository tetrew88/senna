"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.notePriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_notePriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotePriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotePriorityError
    target = NoteTarget()
