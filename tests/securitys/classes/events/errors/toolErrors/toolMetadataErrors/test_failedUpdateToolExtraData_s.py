"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateToolExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateToolExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateToolExtraData
    target = ToolTarget()
