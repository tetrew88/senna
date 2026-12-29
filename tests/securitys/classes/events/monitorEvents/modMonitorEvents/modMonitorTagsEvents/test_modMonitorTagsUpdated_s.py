"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorTagsUpdated
    target = ModMonitorTarget()
