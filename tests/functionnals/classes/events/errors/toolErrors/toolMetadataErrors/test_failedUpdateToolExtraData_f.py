"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateToolExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateToolExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateToolExtraData
    target = ToolTarget()
