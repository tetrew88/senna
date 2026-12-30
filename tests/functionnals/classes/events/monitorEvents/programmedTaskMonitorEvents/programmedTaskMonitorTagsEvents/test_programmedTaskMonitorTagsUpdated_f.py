"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorTagsUpdated
    target = ProgrammedTaskMonitorTarget()
