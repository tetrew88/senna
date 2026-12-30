"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorMetadataEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorMetadataEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorMetadataEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorMetadataEvent
    target = ProgrammedTaskMonitorTarget()
