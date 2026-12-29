"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.userMonitorSerializationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorSerializationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorSerializationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorSerializationError
    target = UserMonitorTarget()
