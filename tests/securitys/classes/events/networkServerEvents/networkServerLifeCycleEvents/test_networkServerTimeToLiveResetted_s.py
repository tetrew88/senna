"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerTimeToLiveResetted
    target = NetworkServerTarget()
