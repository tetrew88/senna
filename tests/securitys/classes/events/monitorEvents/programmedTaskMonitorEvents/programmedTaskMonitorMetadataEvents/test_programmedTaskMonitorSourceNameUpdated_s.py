"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorSourceNameUpdated
    target = ProgrammedTaskMonitorTarget()
