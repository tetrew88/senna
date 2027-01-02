"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedUpdateNoteTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateNoteTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateNoteTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateNoteTags
    target = NoteTarget()
