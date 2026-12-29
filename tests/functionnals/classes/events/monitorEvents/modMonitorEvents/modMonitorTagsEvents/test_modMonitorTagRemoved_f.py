"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorTagRemoved
    target = ModMonitorTarget()
