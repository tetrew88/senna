"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorTagAdded
    target = MonitorTarget()
