"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorTagsEvents.programmedTaskMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorTagsEvent
    target = ProgrammedTaskMonitorTarget()
