"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.failedGetJsonFileRootType import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonFileRootType_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonFileRootType

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonFileRootType
    target = JsonFileTarget()
