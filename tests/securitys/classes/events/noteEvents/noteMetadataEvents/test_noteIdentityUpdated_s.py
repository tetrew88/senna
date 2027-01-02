"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteIdentityUpdated
    target = NoteTarget()
