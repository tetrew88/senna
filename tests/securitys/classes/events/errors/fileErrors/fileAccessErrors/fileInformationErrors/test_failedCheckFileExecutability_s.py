"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileExecutability
    target = FileTarget()
