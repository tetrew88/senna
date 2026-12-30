"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_programmedTaskMonitorIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProgrammedTaskMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProgrammedTaskMonitorIdentityUpdated
    target = ProgrammedTaskMonitorTarget()
