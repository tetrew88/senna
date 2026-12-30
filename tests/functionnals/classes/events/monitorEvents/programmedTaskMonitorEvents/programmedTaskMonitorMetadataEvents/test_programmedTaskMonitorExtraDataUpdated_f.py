"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorExtraDataUpdated
    target = ProgrammedTaskMonitorTarget()
