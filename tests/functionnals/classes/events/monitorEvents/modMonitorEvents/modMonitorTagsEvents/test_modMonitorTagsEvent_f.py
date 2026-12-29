"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.modMonitorEvents.modMonitorTagsEvents.modMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorTagsEvent
    target = ModMonitorTarget()
