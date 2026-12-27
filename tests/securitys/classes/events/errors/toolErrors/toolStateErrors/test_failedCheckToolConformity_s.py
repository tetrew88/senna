"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedCheckToolConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckToolConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckToolConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckToolConformity
    target = ToolTarget()
