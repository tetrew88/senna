"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.noteLifeCycleError import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteLifeCycleError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteLifeCycleError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteLifeCycleError
    target = NoteTarget()
