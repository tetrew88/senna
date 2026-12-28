"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateModExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateModExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateModExtraData
    target = ModTarget()
