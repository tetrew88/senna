"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientLifeCycleErrors.failedResetServerClientTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetServerClientTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetServerClientTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetServerClientTimeToLive
    target = ServerClientTarget()
