"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileExecutability import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileExecutability_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileExecutability

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileExecutability
    target = JsonFileTarget()
