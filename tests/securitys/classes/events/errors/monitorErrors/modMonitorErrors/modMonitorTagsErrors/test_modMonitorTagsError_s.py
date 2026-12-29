"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.modMonitorTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorTagsError
    target = ModMonitorTarget()
