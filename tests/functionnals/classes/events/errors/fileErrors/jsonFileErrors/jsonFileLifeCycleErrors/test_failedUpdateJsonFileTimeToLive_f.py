"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedUpdateJsonFileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonFileTimeToLive
    target = JsonFileTarget()
