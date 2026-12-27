"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileBaseName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileBaseName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileBaseName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileBaseName
    target = JsonFileTarget()
