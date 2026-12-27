"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorTagAdded
    target = ProcessMonitorTarget()
