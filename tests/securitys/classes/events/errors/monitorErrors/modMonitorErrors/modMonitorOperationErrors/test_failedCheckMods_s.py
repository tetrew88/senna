"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedCheckMods import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMods_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMods

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMods
    target = ModMonitorTarget()
