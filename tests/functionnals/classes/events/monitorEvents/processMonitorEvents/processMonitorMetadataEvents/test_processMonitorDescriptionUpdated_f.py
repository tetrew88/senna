"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorDescriptionUpdated
    target = ProcessMonitorTarget()
