"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateToolSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateToolSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateToolSourceName
    target = ToolTarget()
