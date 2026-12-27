"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.monitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorTagsError
    target = MonitorTarget()
