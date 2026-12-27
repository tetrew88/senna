"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.monitorTagsEvents.monitorTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorTagsUpdated
    target = MonitorTarget()
