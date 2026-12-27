"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedResetServerClientTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetServerClientTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetServerClientTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetServerClientTimeToLive
    target = ServerClientTarget()
