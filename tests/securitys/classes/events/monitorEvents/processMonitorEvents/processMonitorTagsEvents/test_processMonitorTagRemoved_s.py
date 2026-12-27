"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorTagRemoved
    target = ProcessMonitorTarget()
