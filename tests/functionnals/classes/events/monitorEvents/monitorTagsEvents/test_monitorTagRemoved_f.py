"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorTagRemoved
    target = MonitorTarget()
