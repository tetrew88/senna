"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorTagsErrors.modMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorTagsError
    target = ModMonitorTarget()
