"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorTagsEvent
    target = ProcessMonitorTarget()
