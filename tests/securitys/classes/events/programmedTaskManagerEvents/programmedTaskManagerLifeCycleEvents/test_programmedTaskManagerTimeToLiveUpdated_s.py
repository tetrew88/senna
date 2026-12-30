"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskManagerTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskManagerTimeToLiveUpdated
    target = ProgrammedTaskManagerTarget()
