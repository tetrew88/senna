"""extra import"""
import unittest

"""core imports"""
from classes.events.programmedTaskManagerEvents.programmedTaskManagerLifeCycleEvents.programmedTaskManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskManagerTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskManagerTimeToLiveUpdated
    target = ProgrammedTaskManagerTarget()
