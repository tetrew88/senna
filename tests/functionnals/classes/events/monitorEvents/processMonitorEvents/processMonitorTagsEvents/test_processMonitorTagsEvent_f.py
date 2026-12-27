"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorTagsEvent
    target = ProcessMonitorTarget()
