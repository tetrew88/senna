"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorTagsUpdated
    target = MonitorTarget()
