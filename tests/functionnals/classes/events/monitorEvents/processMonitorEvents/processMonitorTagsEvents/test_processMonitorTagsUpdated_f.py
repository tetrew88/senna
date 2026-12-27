"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.processMonitorEvents.processMonitorTagsEvents.processMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessMonitorTagsUpdated
    target = ProcessMonitorTarget()
