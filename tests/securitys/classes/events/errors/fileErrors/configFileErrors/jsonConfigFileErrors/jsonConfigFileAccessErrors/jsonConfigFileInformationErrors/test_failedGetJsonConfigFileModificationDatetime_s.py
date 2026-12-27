"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileAccessErrors.jsonConfigFileInformationErrors.failedGetJsonConfigFileModificationDatetime import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetJsonConfigFileModificationDatetime_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetJsonConfigFileModificationDatetime

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetJsonConfigFileModificationDatetime
    target = JsonConfigFileTarget()
