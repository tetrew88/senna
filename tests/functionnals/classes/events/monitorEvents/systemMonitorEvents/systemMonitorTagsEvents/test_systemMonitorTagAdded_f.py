"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorTagAdded
    target = SystemMonitorTarget()
