"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteSerializationErrors.failedDeserializeNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeNote
    target = NoteTarget()
