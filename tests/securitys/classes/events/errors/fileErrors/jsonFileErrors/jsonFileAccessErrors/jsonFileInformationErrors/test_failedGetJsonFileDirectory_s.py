"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileDirectory import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileDirectory_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileDirectory

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileDirectory
    target = JsonFileTarget()
