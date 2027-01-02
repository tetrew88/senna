"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteIdentityUpdated
    target = NoteTarget()
