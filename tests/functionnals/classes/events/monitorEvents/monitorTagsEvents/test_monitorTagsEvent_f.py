"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorTagsEvent
    target = MonitorTarget()
