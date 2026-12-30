"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskTimeToLiveResetted
    target = ProgrammedTaskTarget()
