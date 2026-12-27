"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorSerializationErrors.monitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_monitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the MonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = MonitorSerializationError
    target = MonitorTarget()
