"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedChangeNotePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeNotePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeNotePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeNotePriority
    target = NoteTarget()
