"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedChangeConfigFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeConfigFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeConfigFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeConfigFilePriority
    target = ConfigFileTarget()
