"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.modMonitorErrors.modMonitorSerializationErrors.modMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_modMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ModMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ModMonitorSerializationError
    target = ModMonitorTarget()
