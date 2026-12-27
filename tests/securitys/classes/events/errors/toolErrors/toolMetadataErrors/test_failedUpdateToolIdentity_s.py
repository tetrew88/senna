"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateToolIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateToolIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateToolIdentity
    target = ToolTarget()
