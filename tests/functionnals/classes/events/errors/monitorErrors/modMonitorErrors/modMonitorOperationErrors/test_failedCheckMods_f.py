"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorOperationErrors.failedCheckMods import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMods_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMods

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMods
    target = ModMonitorTarget()
