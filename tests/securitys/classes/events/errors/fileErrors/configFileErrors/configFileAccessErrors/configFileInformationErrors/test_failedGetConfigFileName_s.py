"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileAccessErrors.configFileInformationErrors.failedGetConfigFileName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetConfigFileName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetConfigFileName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetConfigFileName
    target = ConfigFileTarget()
