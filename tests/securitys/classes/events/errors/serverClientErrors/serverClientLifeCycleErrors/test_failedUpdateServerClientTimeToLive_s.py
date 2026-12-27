"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedUpdateServerClientTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateServerClientTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateServerClientTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateServerClientTimeToLive
    target = ServerClientTarget()
