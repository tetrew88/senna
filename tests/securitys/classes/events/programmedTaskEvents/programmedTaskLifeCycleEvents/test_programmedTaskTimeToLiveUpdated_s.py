"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskEvents.programmedTaskLifeCycleEvents.programmedTaskTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskTimeToLiveUpdated
    target = ProgrammedTaskTarget()
