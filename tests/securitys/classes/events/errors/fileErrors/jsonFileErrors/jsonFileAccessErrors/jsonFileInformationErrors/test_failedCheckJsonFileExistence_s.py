"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedCheckJsonFileExistence import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckJsonFileExistence_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckJsonFileExistence

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckJsonFileExistence
    target = JsonFileTarget()
