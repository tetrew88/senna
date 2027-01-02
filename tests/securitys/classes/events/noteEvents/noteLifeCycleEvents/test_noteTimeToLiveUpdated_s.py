"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteTimeToLiveUpdated
    target = NoteTarget()
