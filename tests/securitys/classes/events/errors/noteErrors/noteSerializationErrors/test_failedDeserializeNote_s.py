"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteSerializationErrors.failedDeserializeNote import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeNote_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeNote

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeNote
    target = NoteTarget()
