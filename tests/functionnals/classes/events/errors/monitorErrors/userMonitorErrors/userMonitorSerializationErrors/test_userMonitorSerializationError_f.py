"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.userMonitorSerializationError import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorSerializationError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorSerializationError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorSerializationError
    target = UserMonitorTarget()
