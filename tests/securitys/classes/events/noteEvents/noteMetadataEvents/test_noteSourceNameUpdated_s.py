"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteSourceNameUpdated
    target = NoteTarget()
