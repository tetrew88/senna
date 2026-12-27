"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedResetJsonFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetJsonFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetJsonFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetJsonFileTimeToLive
    target = JsonFileTarget()
