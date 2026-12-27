"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorTagsEvent
    target = SystemMonitorTarget()
