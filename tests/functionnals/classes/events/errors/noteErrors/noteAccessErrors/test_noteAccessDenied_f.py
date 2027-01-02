"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAccessErrors.noteAccessDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteAccessDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteAccessDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteAccessDenied
    target = NoteTarget()
