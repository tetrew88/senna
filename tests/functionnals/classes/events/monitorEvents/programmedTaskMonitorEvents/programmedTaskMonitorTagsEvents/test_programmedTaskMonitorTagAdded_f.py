"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorTagAdded
    target = ProgrammedTaskMonitorTarget()
