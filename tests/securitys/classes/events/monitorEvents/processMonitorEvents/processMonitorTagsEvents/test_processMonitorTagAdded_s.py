"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorTagAdded
    target = ProcessMonitorTarget()
