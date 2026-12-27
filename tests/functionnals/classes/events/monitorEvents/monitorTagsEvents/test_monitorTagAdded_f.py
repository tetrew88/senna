"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorTagAdded
    target = MonitorTarget()
