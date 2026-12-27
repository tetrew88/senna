"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateToolSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateToolSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateToolSourceName
    target = ToolTarget()
