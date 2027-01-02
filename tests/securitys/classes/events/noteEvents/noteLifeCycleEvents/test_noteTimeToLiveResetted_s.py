"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_noteTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NoteTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NoteTimeToLiveResetted
    target = NoteTarget()
