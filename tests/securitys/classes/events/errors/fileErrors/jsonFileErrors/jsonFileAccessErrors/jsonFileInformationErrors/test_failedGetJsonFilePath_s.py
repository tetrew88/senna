"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFilePath
    target = JsonFileTarget()
