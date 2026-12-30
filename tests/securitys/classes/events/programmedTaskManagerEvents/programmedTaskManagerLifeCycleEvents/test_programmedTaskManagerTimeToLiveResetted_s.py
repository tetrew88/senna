"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerTimeToLiveResetted
    target = ProgrammedTaskManagerTarget()
