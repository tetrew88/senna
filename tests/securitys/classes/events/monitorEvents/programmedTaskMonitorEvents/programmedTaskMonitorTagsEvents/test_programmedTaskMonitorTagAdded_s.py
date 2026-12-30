"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorTagAdded
    target = ProgrammedTaskMonitorTarget()
