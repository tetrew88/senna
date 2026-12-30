"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorIdentityUpdated
    target = ProgrammedTaskMonitorTarget()
