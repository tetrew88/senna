"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileStateErrors.failedChangeJsonConfigFilePriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeJsonConfigFilePriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeJsonConfigFilePriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeJsonConfigFilePriority
    target = JsonConfigFileTarget()
