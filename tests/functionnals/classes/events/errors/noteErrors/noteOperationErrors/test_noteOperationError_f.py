"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteOperationErrors.noteOperationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteOperationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteOperationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteOperationError
    target = NoteTarget()
