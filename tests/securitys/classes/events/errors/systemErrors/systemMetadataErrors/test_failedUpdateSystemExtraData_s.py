"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemMetadataErrors.failedUpdateSystemExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSystemExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSystemExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSystemExtraData
    target = SystemTarget()
