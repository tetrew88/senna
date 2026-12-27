"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateToolDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateToolDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateToolDescription
    target = ToolTarget()
