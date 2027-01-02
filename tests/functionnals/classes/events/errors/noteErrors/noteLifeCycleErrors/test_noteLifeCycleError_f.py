"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteLifeCycleErrors.noteLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteLifeCycleError
    target = NoteTarget()
