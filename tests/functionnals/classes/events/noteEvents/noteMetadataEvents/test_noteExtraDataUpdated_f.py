"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteMetadataEvents.noteExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteExtraDataUpdated
    target = NoteTarget()
