"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.modMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_modMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ModMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ModMonitorSerializationError
    target = ModMonitorTarget()
