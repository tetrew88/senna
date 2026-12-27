"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.failedCheckToolChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckToolChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckToolChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckToolChecksum
    target = ToolTarget()
