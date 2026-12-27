"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorMetadataEvents.systemMonitorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorSourceNameUpdated
    target = SystemMonitorTarget()
