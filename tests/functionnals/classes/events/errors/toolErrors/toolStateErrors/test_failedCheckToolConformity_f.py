"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolStateErrors.failedCheckToolConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckToolConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckToolConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckToolConformity
    target = ToolTarget()
