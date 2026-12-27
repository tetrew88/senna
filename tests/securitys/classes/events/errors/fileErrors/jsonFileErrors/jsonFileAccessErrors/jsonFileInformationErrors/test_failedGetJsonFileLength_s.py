"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileLength import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileLength_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileLength

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileLength
    target = JsonFileTarget()
