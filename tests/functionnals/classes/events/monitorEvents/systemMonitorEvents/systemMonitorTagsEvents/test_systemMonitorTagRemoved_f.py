"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorTagRemoved
    target = SystemMonitorTarget()
