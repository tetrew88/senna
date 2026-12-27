"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorStateEvents.systemMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorModificationDenied
    target = SystemMonitorTarget()
