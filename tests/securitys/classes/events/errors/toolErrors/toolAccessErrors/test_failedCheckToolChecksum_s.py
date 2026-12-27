"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolAccessErrors.failedCheckToolChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckToolChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckToolChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckToolChecksum
    target = ToolTarget()
