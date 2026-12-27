"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileWritability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileWritability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileWritability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileWritability
    target = JsonFileTarget()
