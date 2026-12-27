"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorTagsErrors.monitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_monitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MonitorTagsError
    target = MonitorTarget()
