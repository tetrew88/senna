"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteAttributeNotConform
    target = NoteTarget()
