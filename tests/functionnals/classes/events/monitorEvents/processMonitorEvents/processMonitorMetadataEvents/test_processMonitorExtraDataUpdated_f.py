"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorMetadataEvents.processMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorExtraDataUpdated
    target = ProcessMonitorTarget()
