"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskTimeToLiveResetted
    target = ProgrammedTaskTarget()
