"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorActivated
    target = SystemMonitorTarget()
