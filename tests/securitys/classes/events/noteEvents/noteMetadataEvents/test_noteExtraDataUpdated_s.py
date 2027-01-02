"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteExtraDataUpdated
    target = NoteTarget()
