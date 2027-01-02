"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.noteErrors.noteSerializationErrors.failedSerializeNote import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeNote_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeNote

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeNote
    target = NoteTarget()
