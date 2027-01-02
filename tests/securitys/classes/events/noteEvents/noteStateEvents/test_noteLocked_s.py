"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteLocked import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteLocked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteLocked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteLocked
    target = NoteTarget()
