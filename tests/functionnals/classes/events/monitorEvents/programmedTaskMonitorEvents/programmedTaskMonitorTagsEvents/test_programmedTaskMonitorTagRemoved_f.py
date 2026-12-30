"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorTagRemoved
    target = ProgrammedTaskMonitorTarget()
