"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFilePermissions import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFilePermissions_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFilePermissions

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFilePermissions
    target = JsonFileTarget()
