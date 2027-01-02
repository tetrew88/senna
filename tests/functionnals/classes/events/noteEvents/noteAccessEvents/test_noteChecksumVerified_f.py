"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteChecksumVerified
    target = NoteTarget()
