"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteSerializationErrors.noteSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteSerializationError
    target = NoteTarget()
