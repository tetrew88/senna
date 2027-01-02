"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteAccessEvents.noteChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteChecksumVerified
    target = NoteTarget()
