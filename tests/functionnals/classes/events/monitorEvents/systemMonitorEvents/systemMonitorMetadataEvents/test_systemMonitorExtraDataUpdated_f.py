"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorExtraDataUpdated
    target = SystemMonitorTarget()
