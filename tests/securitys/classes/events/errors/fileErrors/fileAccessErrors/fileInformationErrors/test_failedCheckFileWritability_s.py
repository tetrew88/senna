"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileWritability
    target = FileTarget()
