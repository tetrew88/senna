"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorLifeCycleErrors.modMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorLifeCycleError
    target = ModMonitorTarget()
