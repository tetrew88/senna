"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileReadability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileReadability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileReadability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileReadability
    target = JsonFileTarget()
