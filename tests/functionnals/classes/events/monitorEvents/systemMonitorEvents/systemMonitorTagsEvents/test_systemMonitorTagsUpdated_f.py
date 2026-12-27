"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.systemMonitorEvents.systemMonitorTagsEvents.systemMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemMonitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemMonitorTagsUpdated
    target = SystemMonitorTarget()
