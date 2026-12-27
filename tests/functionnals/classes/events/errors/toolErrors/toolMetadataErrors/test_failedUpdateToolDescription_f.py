"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateToolDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateToolDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateToolDescription
    target = ToolTarget()
