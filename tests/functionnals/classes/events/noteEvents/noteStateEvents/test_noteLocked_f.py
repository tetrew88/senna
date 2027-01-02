"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteStateEvents.noteLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteLocked
    target = NoteTarget()
