"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.configFileStateErrors.failedChangeConfigFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeConfigFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeConfigFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeConfigFilePriority
    target = ConfigFileTarget()
