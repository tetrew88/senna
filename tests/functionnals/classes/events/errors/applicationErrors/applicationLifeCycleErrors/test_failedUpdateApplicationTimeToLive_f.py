"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationLifeCycleErrors.failedUpdateApplicationTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationTimeToLive
    target = ApplicationTarget()
