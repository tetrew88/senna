"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerTimeToLiveResetted
    target = ProgrammedTaskManagerTarget()
