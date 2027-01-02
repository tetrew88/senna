"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteTimeToLiveUpdated
    target = NoteTarget()
