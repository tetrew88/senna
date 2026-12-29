"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorTagAdded
    target = ModMonitorTarget()
