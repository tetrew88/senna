"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolConfig import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateToolConfig_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateToolConfig

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateToolConfig
    target = ToolTarget()
