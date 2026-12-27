"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileKeys import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileKeys_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileKeys

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileKeys
    target = JsonFileTarget()
