"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorTagRemoved
    target = MonitorTarget()
