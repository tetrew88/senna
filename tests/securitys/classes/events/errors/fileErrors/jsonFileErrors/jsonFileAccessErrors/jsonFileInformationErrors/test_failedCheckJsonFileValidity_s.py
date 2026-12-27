"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileValidity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileValidity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileValidity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileValidity
    target = JsonFileTarget()
