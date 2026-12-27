"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedUpdateServerClientTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateServerClientTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateServerClientTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateServerClientTimeToLive
    target = ServerClientTarget()
