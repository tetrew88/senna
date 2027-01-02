"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteSerializationEvents.noteSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteSerialized
    target = NoteTarget()
