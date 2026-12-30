"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorTagRemoved
    target = ProgrammedTaskMonitorTarget()
