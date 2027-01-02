"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteAttributeNotConform
    target = NoteTarget()
