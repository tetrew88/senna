"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorTagRemoved
    target = ProcessMonitorTarget()
