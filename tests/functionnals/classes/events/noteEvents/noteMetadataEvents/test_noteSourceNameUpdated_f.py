"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteSourceNameUpdated
    target = NoteTarget()
