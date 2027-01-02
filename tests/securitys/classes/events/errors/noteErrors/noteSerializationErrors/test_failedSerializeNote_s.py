"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteSerializationErrors.failedSerializeNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeNote
    target = NoteTarget()
