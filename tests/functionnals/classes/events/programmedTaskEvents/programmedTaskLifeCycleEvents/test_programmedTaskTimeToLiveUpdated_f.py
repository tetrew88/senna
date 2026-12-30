"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskTimeToLiveUpdated
    target = ProgrammedTaskTarget()
