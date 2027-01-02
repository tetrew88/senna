"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteStateErrors.failedChangeNotePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeNotePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeNotePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeNotePriority
    target = NoteTarget()
