"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorMetadataEvents.programmedTaskMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_programmedTaskMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProgrammedTaskMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProgrammedTaskMonitorSourceNameUpdated
    target = ProgrammedTaskMonitorTarget()
