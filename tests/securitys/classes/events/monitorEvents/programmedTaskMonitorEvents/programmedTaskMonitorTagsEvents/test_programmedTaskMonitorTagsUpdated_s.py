"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorTagsUpdated
    target = ProgrammedTaskMonitorTarget()
