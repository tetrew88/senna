"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileName
    target = JsonConfigFileTarget()
