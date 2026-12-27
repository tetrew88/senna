"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_processMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessMonitorTagsUpdated
    target = ProcessMonitorTarget()
