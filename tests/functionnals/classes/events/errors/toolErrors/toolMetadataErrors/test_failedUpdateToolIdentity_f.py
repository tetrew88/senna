"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateToolIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateToolIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateToolIdentity
    target = ToolTarget()
