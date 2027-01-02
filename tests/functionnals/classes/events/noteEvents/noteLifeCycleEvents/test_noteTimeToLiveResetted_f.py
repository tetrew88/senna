"""extra import"""
import unittest

"""core imports"""
from classes.events.noteEvents.noteLifeCycleEvents.noteTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_noteTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NoteTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NoteTimeToLiveResetted
    target = NoteTarget()
