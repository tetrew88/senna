"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileRootType import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileRootType_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileRootType

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileRootType
    target = JsonConfigFileTarget()
