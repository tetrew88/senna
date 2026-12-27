"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerLifeCycleEvents.networkServerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_networkServerTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NetworkServerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NetworkServerTimeToLiveUpdated
    target = NetworkServerTarget()
