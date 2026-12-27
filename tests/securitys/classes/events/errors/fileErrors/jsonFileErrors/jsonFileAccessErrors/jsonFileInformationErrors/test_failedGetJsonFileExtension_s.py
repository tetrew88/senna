"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileExtension import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileExtension_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileExtension

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileExtension
    target = JsonFileTarget()
