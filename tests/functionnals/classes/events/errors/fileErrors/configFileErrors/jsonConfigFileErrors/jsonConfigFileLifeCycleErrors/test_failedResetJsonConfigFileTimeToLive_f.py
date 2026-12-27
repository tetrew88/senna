"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.configFileErrors.jsonConfigFileErrors.jsonConfigFileLifeCycleErrors.failedResetJsonConfigFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetJsonConfigFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetJsonConfigFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetJsonConfigFileTimeToLive
    target = JsonConfigFileTarget()
