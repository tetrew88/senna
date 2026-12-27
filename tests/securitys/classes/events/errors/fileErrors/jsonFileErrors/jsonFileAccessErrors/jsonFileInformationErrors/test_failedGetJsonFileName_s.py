"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileName
    target = JsonFileTarget()
