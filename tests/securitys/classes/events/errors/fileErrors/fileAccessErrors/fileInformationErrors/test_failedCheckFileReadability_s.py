"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileAccessErrors.fileInformationErrors.failedCheckFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckFileReadability
    target = FileTarget()
