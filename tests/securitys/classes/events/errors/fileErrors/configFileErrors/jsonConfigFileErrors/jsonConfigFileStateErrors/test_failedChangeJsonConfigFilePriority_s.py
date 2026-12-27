"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedChangeJsonConfigFilePriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeJsonConfigFilePriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeJsonConfigFilePriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeJsonConfigFilePriority
    target = JsonConfigFileTarget()
