"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteTagsErrors.failedUpdateNoteTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateNoteTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateNoteTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateNoteTags
    target = NoteTarget()
