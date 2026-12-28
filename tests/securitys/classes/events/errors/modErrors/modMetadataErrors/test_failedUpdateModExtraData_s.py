"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.modErrors.modMetadataErrors.failedUpdateModExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateModExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateModExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateModExtraData
    target = ModTarget()
